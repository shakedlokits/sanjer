from typing import List, Dict, TypedDict, Any, Union, Literal, NotRequired

class ResponseMetadata(TypedDict, total=False):
    next_cursor: str

class EditedInfo(TypedDict):
    user: str
    ts: str

class Reaction(TypedDict):
    name: str
    users: List[str]
    count: int

class BotIcons(TypedDict, total=False):
    image_36: NotRequired[str]
    image_48: NotRequired[str]
    image_72: NotRequired[str]

class BotProfile(TypedDict, total=False):
    id: str
    app_id: NotRequired[str]
    name: NotRequired[str]
    icons: NotRequired[BotIcons]
    deleted: NotRequired[bool]
    updated: NotRequired[int]
    team_id: NotRequired[str]

class MessageMetadata(TypedDict, total=False):
    event_type: str
    event_payload: Dict[str, Any]

class AttachmentField(TypedDict, total=False):
    title: str
    value: str
    short: NotRequired[bool]

class Attachment(TypedDict, total=False):
    fallback: NotRequired[str]
    color: NotRequired[str]
    pretext: NotRequired[str]
    author_name: NotRequired[str]
    author_link: NotRequired[str]
    author_icon: NotRequired[str]
    title: NotRequired[str]
    title_link: NotRequired[str]
    text: NotRequired[str]
    fields: NotRequired[List[AttachmentField]]
    image_url: NotRequired[str]
    thumb_url: NotRequired[str]
    footer: NotRequired[str]
    footer_icon: NotRequired[str]
    ts: NotRequired[Union[int, str]]
    blocks: NotRequired[List[Dict[str, Any]]]

class FileObj(TypedDict, total=False):
    id: str
    created: NotRequired[int]
    timestamp: NotRequired[int]
    name: NotRequired[str]
    title: NotRequired[str]
    mimetype: NotRequired[str]
    filetype: NotRequired[str]
    pretty_type: NotRequired[str]
    user: NotRequired[str]
    size: NotRequired[int]
    url_private: NotRequired[str]
    url_private_download: NotRequired[str]
    permalink: NotRequired[str]
    is_public: NotRequired[bool]
    public_url_shared: NotRequired[bool]
    mode: NotRequired[str]
    external_type: NotRequired[str]
    file_access: NotRequired[str]  # e.g., "check_file_info" marker

class Message(TypedDict, total=False):
    # Core
    type: Literal["message"]
    ts: str
    text: NotRequired[str]
    user: NotRequired[str]                 # human author
    team: NotRequired[str]
    client_msg_id: NotRequired[str]
    blocks: NotRequired[List[Dict[str, Any]]]  # Block Kit; see Block Kit reference
    attachments: NotRequired[List[Attachment]] # legacy/secondary UI
    metadata: NotRequired[MessageMetadata]

    # Bot authorship
    bot_id: NotRequired[str]
    bot_profile: NotRequired[BotProfile]
    username: NotRequired[str]             # legacy username display for classic apps
    display_as_bot: NotRequired[bool]

    # Threading
    thread_ts: NotRequired[str]            # present when message is in a thread
    reply_count: NotRequired[int]          # only on thread parent
    reply_users_count: NotRequired[int]    # only on thread parent
    reply_users: NotRequired[List[str]]    # only on thread parent (first up to 5)
    latest_reply: NotRequired[str]         # only on thread parent
    subscribed: NotRequired[bool]          # whether caller is subscribed to thread
    parent_user_id: NotRequired[str]       # author of parent, when this is a reply

    # Reactions
    reactions: NotRequired[List[Reaction]] # present if any reactions exist

    # Edit info
    edited: NotRequired[EditedInfo]

    # Files
    files: NotRequired[List[FileObj]]
    upload: NotRequired[bool]              # true while upload in progress (rare)

    # Pins & stars (caller-scoped booleans/arrays)
    is_starred: NotRequired[bool]
    pinned_to: NotRequired[List[str]]      # channel IDs

    # Visibility / limits
    is_limited: NotRequired[bool]          # free plan history limit indicator

    # Subtype (numerous values exist; treat as free string)
    subtype: NotRequired[str]              # e.g., "bot_message","file_share","thread_broadcast",...

    # Misc
    source_team: NotRequired[str]
    user_team: NotRequired[str]
    app_id: NotRequired[str]
    icons: NotRequired[BotIcons]           # legacy per-message icons

class ConversationsHistorySuccess(TypedDict, total=False):
    ok: Literal[True]
    messages: List[Message]
    has_more: bool
    response_metadata: NotRequired[ResponseMetadata]

class ConversationsHistoryError(TypedDict, total=False):
    ok: Literal[False]
    error: str
    warning: NotRequired[str]
    response_metadata: NotRequired[ResponseMetadata]
    needed: NotRequired[str]
    provided: NotRequired[str]

ConversationsHistoryResponse = Union[
    ConversationsHistorySuccess,
    ConversationsHistoryError,
]