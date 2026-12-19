"""Response shapes (``TypedDict``) — the client returns plain dicts.

Field names match https://saveapi.org/en/docs/. Fields the source does not
provide are ``None`` rather than missing.
"""

from __future__ import annotations

from typing import Literal, Optional, TypedDict

from typing_extensions import NotRequired


class Credits(TypedDict):
    spent: float
    remaining: Optional[float]


class Media(TypedDict):
    type: Literal["video", "image", "audio"]
    url: str
    ext: Optional[str]
    quality: Optional[str]
    width: Optional[int]
    height: Optional[int]
    size_mb: Optional[float]
    watermark: Optional[bool]


class Format(TypedDict):
    """A ready rendition the source itself offers (TikTok, VK, Likee)."""

    format: str
    label: str
    type: Literal["video", "audio"]
    size_mb: Optional[float]
    exact: bool
    url: str
    watermark: NotRequired[Optional[bool]]


class Meta(TypedDict, total=False):
    title: Optional[str]
    text: Optional[str]
    author: Optional[str]
    author_url: Optional[str]
    thumbnail: Optional[str]
    duration: Optional[float]
    views: Optional[int]
    published_at: Optional[int]
    username: Optional[str]
    author_avatar: Optional[str]
    author_verified: Optional[bool]
    likes: Optional[int]
    comments: Optional[int]
    shares: Optional[int]
    saves: Optional[int]
    location: Optional[str]
    region: Optional[str]
    music: Optional[dict]


class DownloadResult(TypedDict):
    """``/v1/download`` and ``/v1/{platform}``."""

    success: Literal[True]
    platform: str
    type: str
    source_url: str
    video_id: Optional[str]
    medias: list[Media]
    music: Optional[Media]
    meta: Meta
    formats: NotRequired[list[Format]]
    recommended_format: NotRequired[Optional[str]]
    credits: Credits


class YouTubeFormat(TypedDict):
    quality: str
    file_size: Optional[int]
    file_size_str: Optional[str]
    exact: bool
    #: ``h264`` up to 1080p, ``vp9`` for 1440p / 2160p (MP4 either way),
    #: ``aac`` for m4a. Absent on answers that do not say.
    codec: NotRequired[str]


class YouTubeInfo(TypedDict):
    success: Literal[True]
    platform: Literal["youtube"]
    source_url: str
    video_id: str
    title: str
    author: Optional[str]
    duration_seconds: Optional[int]
    duration_str: Optional[str]
    thumbnail: Optional[str]
    is_short: bool
    formats: list[YouTubeFormat]
    audio_formats: list[YouTubeFormat]
    credits: Credits


class YouTubeLink(TypedDict):
    success: Literal[True]
    platform: Literal["youtube"]
    source_url: str
    video_id: str
    url: str
    filename: str
    quality: str
    mode: Literal["video", "audio"]
    ext: str
    file_size: Optional[int]
    file_size_str: Optional[str]
    exact: bool
    seekable: bool
    expires: int
    title: str
    duration_seconds: Optional[int]
    duration_str: Optional[str]
    thumbnail: Optional[str]
    codec: NotRequired[str]
    credits: Credits


class TranscriptSegment(TypedDict):
    start: float
    duration: float
    text: str


class TranscriptTracks(TypedDict):
    #: Languages of uploader-written tracks.
    manual: list[str]
    #: Language of the speech-recognition track, ``None`` when there is none.
    auto: Optional[str]


class Transcript(TypedDict):
    """``/v1/youtube/transcript`` with ``format="json"``."""

    success: Literal[True]
    platform: Literal["youtube"]
    source_url: str
    video_id: str
    title: Optional[str]
    author: Optional[str]
    duration_seconds: Optional[int]
    duration_str: Optional[str]
    thumbnail: Optional[str]
    #: Code of the track served, e.g. ``en`` or ``pt-BR``.
    language: str
    language_name: Optional[str]
    #: ``manual`` (written by the uploader) or ``auto`` (speech recognition).
    kind: Literal["manual", "auto"]
    available: TranscriptTracks
    format: Literal["json"]
    segments_count: int
    segments: list[TranscriptSegment]
    full_text: str
    credits: Credits


class TranscriptFile(TypedDict):
    """``/v1/youtube/transcript`` with ``format="text" | "srt" | "vtt"``:
    the API answers with the file itself; these facts come from its headers."""

    #: The file: plain text, SRT or WebVTT.
    content: str
    format: Literal["text", "srt", "vtt"]
    content_type: str
    language: Optional[str]
    kind: Optional[str]
    credits: Credits


class Detection(TypedDict):
    success: Literal[True]
    supported: bool
    platform: Optional[str]
    name: NotRequired[Optional[str]]
    host: NotRequired[Optional[str]]
    formats: NotRequired[bool]


#: 1440p and 2160p are VP9 in MP4 and cost 25 credits instead of 10.
YouTubeQuality = Literal["144p", "240p", "360p", "480p", "720p", "1080p", "1440p", "2160p", "mp3", "m4a"]
TranscriptType = Literal["any", "manual", "auto"]
TranscriptFormat = Literal["json", "text", "srt", "vtt"]
