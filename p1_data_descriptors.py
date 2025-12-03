import numbers

class IntegerField:
    def __init__(self, min_, max_):
        self._min = min_
        self._max = max_

    def __set_name__(self, owner_class, prop_name):
        self.prop_name = prop_name
        
    def __set__(self, instance, value):
        if not isinstance(value, numbers.Integral):
            raise ValueError(f'{self.prop_name} 必須是整數。')
        if self._min is not None and value < self._min:
            raise ValueError(f'{self.prop_name} 必須 >= {self._min}。')
        if self._max is not None and value > self._max:
            raise ValueError(f'{self.prop_name} 必須 <= {self._max}')
        instance.__dict__[self.prop_name] = value
        
    def __get__(self, instance, owner_class):
        if instance is None:
            return self
        else:
            return instance.__dict__.get(self.prop_name, None)

class CharField:
    def __init__(self, min_=None, max_=None):
        min_ = min_ or 0  # 如果 min_ 是 None
        min_ = max(min_, 0)  # 負值改成 0
        self._min = min_
        self._max = max_

    def __set_name__(self, owner_class, prop_name):
        self.prop_name = prop_name
        
    def __set__(self, instance, value):
        if not isinstance(value, str):
            raise ValueError(f'{self.prop_name} 必須是字串。')
        if self._min is not None and len(value) < self._min:
            raise ValueError(f'{self.prop_name} 必須 >= {self._min} 字元。')
        if self._max is not None and len(value) > self._max:
            raise ValueError(f'{self.prop_name} 必須 <= {self._max} 字元')
        instance.__dict__[self.prop_name] = value
        
    def __get__(self, instance, owner_class):
        if instance is None:
            return self
        else:
            return instance.__dict__.get(self.prop_name, None)