# pypurs: raw
import asyncio


class _TestPromise:
    def __init__(self, ok, val):
        self._state = 1 if ok else 2
        self._value = val

    def then_or_catch(self, on_ok, on_err):
        nxt = _TestPromise(True, None)

        def _run():
            try:
                if self._state == 1:
                    res = on_ok(self._value) if on_ok is not None else self._value
                    nxt._state = 1
                    nxt._value = res
                elif on_err is not None:
                    nxt._state = 1
                    nxt._value = on_err(self._value)
                else:
                    nxt._state = 2
                    nxt._value = self._value
            except Exception as exc:
                nxt._state = 2
                nxt._value = exc

        try:
            asyncio.get_running_loop().call_soon(_run)
        except RuntimeError:
            _run()
        return nxt


helloPromise = _TestPromise(True, "Hello")
goodbyePromise = _TestPromise(False, "Goodbye")
errPromise = _TestPromise(False, RuntimeError("err"))
customErrPromise = _TestPromise(False, {"code": "err"})
