import asyncio
import weakref
import inspect
from typing import Any, Callable, Awaitable

import flet


class ClientStorageManager:
    __instance = None
    default_storage = {
        "safe_mode": False,
        "theme_mode": "system",
        "initial_setup": False
    }

    def __new__(cls, page=None):
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)
        return cls.__instance

    def __init__(self, page: flet.Page = None):
        if not hasattr(self, '_initialized'):
            if page is None:
                raise ValueError("page not passed on first creation")
            self._initialized = True
            self.page = page
            self.storage = page.client_storage
            self.spare_storage = self.default_storage.copy()

            self._subscribers: dict[str, set[weakref.ref]] = {}
            self._global_subscribers: set[weakref.ref] = set()

    @classmethod
    async def initialize_defaults(cls, page: flet.Page):
        self = ClientStorageManager(page)

        try:
            for key, value in self.default_storage.items():
                if await self.storage.get_async(key) is None:
                    await self.storage.set_async(key, value)
        except Exception as e:
            return
        
        return self

    def subscribe(
            self,
            callback:
            Callable[[str, Any], None] |
            Callable[[str, Any], Awaitable] |
            Callable[[Any], None] |
            Callable[[Any], Awaitable] |
            None = None,
            key: str | None = None
        ):
        if inspect.ismethod(callback):
            weak_callback = weakref.WeakMethod(callback, self.unsubscribe_by_weakref)
        else:
            weak_callback = weakref.ref(callback, self.unsubscribe_by_weakref)

        if key is None:
            self._global_subscribers.add(weak_callback)
        else:
            if key not in self._subscribers:
                self._subscribers[key] = set()
            
            self._subscribers[key].add(weak_callback)

    def unsubscribe_by_weakref(self, weak_callback: weakref.ref):
        self._global_subscribers = {
            wref for wref in self._global_subscribers 
            if wref != weak_callback
        }
        
        for key in self._subscribers.copy():
            if weak_callback in self._subscribers[key]:
                self._subscribers[key] = {
                    wref for wref in self._subscribers[key] 
                    if wref != weak_callback
                }

    def unsubscribe(
            self,
            callback:
            Callable[[str, Any], None] |
            Callable[[str, Any], Awaitable] |
            Callable[[Any], None] |
            Callable[[Any], Awaitable] |
            None = None
        ):
        self._global_subscribers = {
            wref for wref in self._global_subscribers 
            if wref() != callback
        }
        for key in self._subscribers.copy():
            self._subscribers[key] = {
                wref for wref in self._subscribers[key] 
                if wref() != callback
            }

    async def _notify(self, key: str, value: Any):
        for weak_callback in self._global_subscribers:
            callback = weak_callback()
            if callback is None:
                continue
            elif inspect.iscoroutinefunction(callback):
                asyncio.create_task(callback(key, value))
            else:
                callback(key, value)

        if key in self._subscribers:
            for weak_callback in self._subscribers[key]:
                callback = weak_callback()
                if callback is None:
                    continue
                if inspect.iscoroutinefunction(callback):
                    asyncio.create_task(callback(value))
                else:
                    callback(value)

    async def get(self, key: str, default: Any | None = None) -> Any:
        try:
            value = await self.storage.get_async(key)
            if value is None:
                return default
            return value
        except Exception as e:
            print(e)
            return self.spare_storage.get(key, default)

    async def set(self, key: str, value: Any) -> None:
        try:
            await self.storage.set_async(key, value)
            asyncio.create_task(self._notify(key, value))
        except Exception as e:
            print(e)
            self.spare_storage[key] = value
            asyncio.create_task(self._notify(key, value))