import random
import uuid
from typing import Any, Annotated, get_args, get_origin, get_type_hints, Union
import types

import rstr

from src.main.api.generators.creation_rule import CreationRule


class RandomModelGenerator:
    @staticmethod
    def _is_union(tp) -> bool:
        return get_origin(tp) in (Union, types.UnionType)

    @staticmethod
    def _unwrap_union(tp):
        return [t for t in get_args(tp) if t is not type(None)]

    @staticmethod
    def generate(cls: type) -> Any:
        type_hints = get_type_hints(cls, include_extras=True)
        init_data = {}

        for field_name, annotated_type in type_hints.items():
            rule = None
            actual_type = annotated_type

            if get_origin(annotated_type) is Annotated:
                actual_type, *annotations = get_args(annotated_type)
                for ann in annotations:
                    if isinstance(ann, CreationRule):
                        rule = ann

            if rule and rule.regex:
                value = RandomModelGenerator._generate_from_regex(rule.regex, actual_type)
            elif rule and rule.min_value is not None and rule.max_value is not None:
                value = RandomModelGenerator._generate_from_rule(rule, actual_type)
            else:
                value = RandomModelGenerator._generate_value(actual_type)

            init_data[field_name] = value

        return cls(**init_data)

    @staticmethod
    def _generate_from_rule(rule: CreationRule, field_type: type) -> Any:
        if RandomModelGenerator._is_union(field_type):
            args = RandomModelGenerator._unwrap_union(field_type)
            if float in args:
                return round(random.uniform(float(rule.min_value), float(rule.max_value)), 2)
            if int in args:
                return random.randint(int(rule.min_value), int(rule.max_value))
            return RandomModelGenerator._generate_from_rule(rule, args[0])

        if field_type is int:
            return random.randint(int(rule.min_value), int(rule.max_value))
        if field_type is float:
            return round(random.uniform(float(rule.min_value), float(rule.max_value)), 2)
        return None

    @staticmethod
    def _generate_from_regex(regex: str, field_type: type) -> Any:
        generated = rstr.xeger(regex)
        if field_type is int:
            return int(generated)
        if field_type is float:
            return float(generated)
        return generated

    @staticmethod
    def _generate_value(field_type: type) -> Any:
        if RandomModelGenerator._is_union(field_type):
            args = RandomModelGenerator._unwrap_union(field_type)
            return RandomModelGenerator._generate_value(args[0])

        if field_type is str:
            return str(uuid.uuid4())[:8]
        if field_type is int:
            return random.randint(1, 9999)
        if field_type is float:
            return round(random.uniform(1000, 9000), 2)
        if field_type is bool:
            return random.choice([True, False])
        if field_type is list:
            return [str(uuid.uuid4())[:5]]
        if isinstance(field_type, type):
            return RandomModelGenerator.generate(field_type)
        return None
