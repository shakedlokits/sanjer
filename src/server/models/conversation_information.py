from typing import List, TypedDict, Optional

class ConversationTopic(TypedDict):
    value: str
    creator: str
    last_set: int

class ConversationPurpose(TypedDict):
    value: str
    creator: str
    last_set: int

class ConversationChannel(TypedDict, total=False):
    id: str
    name: Optional[str]
    is_channel: bool
    is_group: bool
    is_im: bool
    is_mpim: bool
    is_private: bool
    created: int
    is_archived: bool
    is_general: bool
    unlinked: int
    name_normalized: Optional[str]
    is_shared: bool
    is_frozen: bool
    is_org_shared: bool
    is_pending_ext_shared: bool
    pending_shared: List[str]
    context_team_id: str
    updated: Optional[int]
    parent_conversation: Optional[str]
    creator: Optional[str]
    is_ext_shared: bool
    shared_team_ids: List[str]
    pending_connected_team_ids: List[str]
    is_member: bool
    topic: ConversationTopic
    purpose: ConversationPurpose
    properties: Optional[dict]
    previous_names: Optional[List[str]]

class ConversationInfoResponse(TypedDict):
    ok: bool
    channel: ConversationChannel