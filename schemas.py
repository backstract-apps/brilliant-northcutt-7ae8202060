from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class EvolutionEvents(BaseModel):
    pet_id: int
    from_stage: str
    to_stage: str
    care_points_at_evolution: int
    created_at_dt: Any


class ReadEvolutionEvents(BaseModel):
    pet_id: int
    from_stage: str
    to_stage: str
    care_points_at_evolution: int
    created_at_dt: Any
    class Config:
        from_attributes = True


class PetActionLog(BaseModel):
    pet_id: int
    action_type: str
    hunger_delta: int
    happiness_delta: int
    energy_delta: int
    cleanliness_delta: int
    care_points_delta: int
    coins_delta: int
    meta: Optional[str]=None
    created_at_dt: Any


class ReadPetActionLog(BaseModel):
    pet_id: int
    action_type: str
    hunger_delta: int
    happiness_delta: int
    energy_delta: int
    cleanliness_delta: int
    care_points_delta: int
    coins_delta: int
    meta: Optional[str]=None
    created_at_dt: Any
    class Config:
        from_attributes = True


class Pets(BaseModel):
    slug: str
    owner_token: str
    name: str
    type: str
    personality: str
    base_color: str
    stage: str
    mood: str
    hunger: int
    happiness: int
    energy: int
    cleanliness: int
    care_points: int
    coins: int
    is_sleeping: int
    equipped_accessory: Optional[str]=None
    equipped_wallpaper: Optional[str]=None
    equipped_rug: Optional[str]=None
    equipped_toy: Optional[str]=None
    inventory: str
    reaction_counts: str
    last_updated_at_dt: Any
    created_at_dt: Any


class ReadPets(BaseModel):
    slug: str
    owner_token: str
    name: str
    type: str
    personality: str
    base_color: str
    stage: str
    mood: str
    hunger: int
    happiness: int
    energy: int
    cleanliness: int
    care_points: int
    coins: int
    is_sleeping: int
    equipped_accessory: Optional[str]=None
    equipped_wallpaper: Optional[str]=None
    equipped_rug: Optional[str]=None
    equipped_toy: Optional[str]=None
    inventory: str
    reaction_counts: str
    last_updated_at_dt: Any
    created_at_dt: Any
    class Config:
        from_attributes = True


class Reactions(BaseModel):
    pet_id: int
    reaction_type: str
    visitor_key: Optional[str]=None
    created_at_dt: Any


class ReadReactions(BaseModel):
    pet_id: int
    reaction_type: str
    visitor_key: Optional[str]=None
    created_at_dt: Any
    class Config:
        from_attributes = True


class ShopItems(BaseModel):
    item_key: str
    name: str
    category: str
    coin_cost: int
    description: Optional[str]=None
    sort_order: int
    created_at_dt: Any


class ReadShopItems(BaseModel):
    item_key: str
    name: str
    category: str
    coin_cost: int
    description: Optional[str]=None
    sort_order: int
    created_at_dt: Any
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPets(BaseModel):
    slug: str = Field(..., max_length=100)
    owner_token: str = Field(..., max_length=255)
    name: str = Field(..., max_length=100)
    type: str = Field(..., max_length=50)
    personality: str = Field(..., max_length=50)
    base_color: str = Field(..., max_length=20)
    stage: str = Field(..., max_length=20)
    mood: str = Field(..., max_length=20)
    hunger: Union[int, float] = Field(...)
    happiness: Union[int, float] = Field(...)
    energy: Union[int, float] = Field(...)
    cleanliness: Union[int, float] = Field(...)
    care_points: Union[int, float] = Field(...)
    coins: Union[int, float] = Field(...)
    is_sleeping: Union[int, float] = Field(...)
    equipped_accessory: Optional[str]=None
    equipped_wallpaper: Optional[str]=None
    equipped_rug: Optional[str]=None
    equipped_toy: Optional[str]=None
    inventory: str = Field(..., max_length=100)
    reaction_counts: str = Field(..., max_length=100)
    last_updated_at_dt: str = Field(..., max_length=100)
    created_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutPetsId(BaseModel):
    id: str = Field(..., max_length=100)
    slug: str = Field(..., max_length=100)
    owner_token: str = Field(..., max_length=255)
    name: str = Field(..., max_length=100)
    type: str = Field(..., max_length=50)
    personality: str = Field(..., max_length=50)
    base_color: str = Field(..., max_length=20)
    stage: str = Field(..., max_length=20)
    mood: str = Field(..., max_length=20)
    hunger: Union[int, float] = Field(...)
    happiness: Union[int, float] = Field(...)
    energy: Union[int, float] = Field(...)
    cleanliness: Union[int, float] = Field(...)
    care_points: Union[int, float] = Field(...)
    coins: Union[int, float] = Field(...)
    is_sleeping: Union[int, float] = Field(...)
    equipped_accessory: Optional[str]=None
    equipped_wallpaper: Optional[str]=None
    equipped_rug: Optional[str]=None
    equipped_toy: Optional[str]=None
    inventory: str = Field(..., max_length=100)
    reaction_counts: str = Field(..., max_length=100)
    last_updated_at_dt: str = Field(..., max_length=100)
    created_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostEvolutionEvents(BaseModel):
    pet_id: Union[int, float] = Field(...)
    from_stage: str = Field(..., max_length=20)
    to_stage: str = Field(..., max_length=20)
    care_points_at_evolution: Union[int, float] = Field(...)
    created_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostShopItems(BaseModel):
    item_key: str = Field(..., max_length=50)
    name: str = Field(..., max_length=100)
    category: str = Field(..., max_length=50)
    coin_cost: Union[int, float] = Field(...)
    description: Optional[str]=None
    sort_order: Union[int, float] = Field(...)
    created_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostReactions(BaseModel):
    pet_id: Union[int, float] = Field(...)
    reaction_type: str = Field(..., max_length=50)
    visitor_key: Optional[str]=None
    created_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutReactionsId(BaseModel):
    id: str = Field(..., max_length=100)
    pet_id: Union[int, float] = Field(...)
    reaction_type: str = Field(..., max_length=50)
    visitor_key: Optional[str]=None
    created_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPetActionLog(BaseModel):
    pet_id: Union[int, float] = Field(...)
    action_type: str = Field(..., max_length=50)
    hunger_delta: Union[int, float] = Field(...)
    happiness_delta: Union[int, float] = Field(...)
    energy_delta: Union[int, float] = Field(...)
    cleanliness_delta: Union[int, float] = Field(...)
    care_points_delta: Union[int, float] = Field(...)
    coins_delta: Union[int, float] = Field(...)
    meta: Optional[str]=None
    created_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutShopItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    item_key: str = Field(..., max_length=50)
    name: str = Field(..., max_length=100)
    category: str = Field(..., max_length=50)
    coin_cost: Union[int, float] = Field(...)
    description: Optional[str]=None
    sort_order: Union[int, float] = Field(...)
    created_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutEvolutionEventsId(BaseModel):
    id: str = Field(..., max_length=100)
    pet_id: Union[int, float] = Field(...)
    from_stage: str = Field(..., max_length=20)
    to_stage: str = Field(..., max_length=20)
    care_points_at_evolution: Union[int, float] = Field(...)
    created_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PutPetActionLogId(BaseModel):
    id: str = Field(..., max_length=100)
    pet_id: Union[int, float] = Field(...)
    action_type: str = Field(..., max_length=50)
    hunger_delta: Union[int, float] = Field(...)
    happiness_delta: Union[int, float] = Field(...)
    energy_delta: Union[int, float] = Field(...)
    cleanliness_delta: Union[int, float] = Field(...)
    care_points_delta: Union[int, float] = Field(...)
    coins_delta: Union[int, float] = Field(...)
    meta: Optional[str]=None
    created_at_dt: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetPetsIdQueryParams(BaseModel):
    """Query parameter validation for get_pets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePetsIdQueryParams(BaseModel):
    """Query parameter validation for delete_pets_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEvolutionEventsIdQueryParams(BaseModel):
    """Query parameter validation for get_evolution_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetShopItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_shop_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReactionsIdQueryParams(BaseModel):
    """Query parameter validation for get_reactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReactionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reactions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPetActionLogIdQueryParams(BaseModel):
    """Query parameter validation for get_pet_action_log_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteShopItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_shop_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEvolutionEventsIdQueryParams(BaseModel):
    """Query parameter validation for delete_evolution_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePetActionLogIdQueryParams(BaseModel):
    """Query parameter validation for delete_pet_action_log_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
