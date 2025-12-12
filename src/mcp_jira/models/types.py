"""Type definitions and Pydantic models for JIRA entities."""

from datetime import datetime
from typing import Any, Dict, List, Optional, Union

from pydantic import BaseModel, Field


class JiraUser(BaseModel):
    """JIRA user representation."""

    account_id: Optional[str] = Field(default=None, alias="accountId")
    display_name: Optional[str] = Field(default=None, alias="displayName")
    email_address: Optional[str] = Field(default=None, alias="emailAddress")
    active: bool = True
    
    class Config:
        populate_by_name = True


class IssueType(BaseModel):
    """JIRA issue type."""

    id: str
    name: str
    description: Optional[str] = None
    subtask: bool = False


class Priority(BaseModel):
    """JIRA priority."""

    id: str
    name: str
    icon_url: Optional[str] = Field(default=None, alias="iconUrl")
    
    class Config:
        populate_by_name = True


class Status(BaseModel):
    """JIRA status."""

    id: str
    name: str
    description: Optional[str] = None
    status_category: Optional[Dict[str, Any]] = Field(default=None, alias="statusCategory")
    
    class Config:
        populate_by_name = True


class Project(BaseModel):
    """JIRA project."""

    id: str
    key: str
    name: str
    description: Optional[str] = None
    project_type_key: Optional[str] = Field(default=None, alias="projectTypeKey")
    lead: Optional[JiraUser] = None
    
    class Config:
        populate_by_name = True


class CustomField(BaseModel):
    """Custom field metadata."""

    id: str
    name: str
    custom: bool = True
    schema: Optional[Dict[str, Any]] = None
    searchable: bool = True


class Comment(BaseModel):
    """JIRA comment."""

    id: str
    author: Optional[JiraUser] = None
    body: Union[str, Dict[str, Any]]  # Can be plain text or ADF
    created: Optional[datetime] = None
    updated: Optional[datetime] = None
    
    class Config:
        populate_by_name = True


class Attachment(BaseModel):
    """JIRA attachment."""

    id: str
    filename: str
    author: Optional[JiraUser] = None
    created: Optional[datetime] = None
    size: int
    mime_type: Optional[str] = Field(default=None, alias="mimeType")
    content: Optional[str] = None  # URL to content
    
    class Config:
        populate_by_name = True


class Transition(BaseModel):
    """JIRA workflow transition."""

    id: str
    name: str
    to: Optional[Status] = None
    has_screen: bool = Field(default=False, alias="hasScreen")
    is_global: bool = Field(default=False, alias="isGlobal")
    is_initial: bool = Field(default=False, alias="isInitial")
    is_conditional: bool = Field(default=False, alias="isConditional")
    fields: Optional[Dict[str, Any]] = None
    
    class Config:
        populate_by_name = True


class IssueFields(BaseModel):
    """JIRA issue fields."""

    summary: str
    description: Optional[Union[str, Dict[str, Any]]] = None
    project: Optional[Union[str, Project, Dict[str, Any]]] = None
    issuetype: Optional[Union[str, IssueType, Dict[str, Any]]] = None
    priority: Optional[Union[str, Priority, Dict[str, Any]]] = None
    assignee: Optional[Union[str, JiraUser, Dict[str, Any]]] = None
    reporter: Optional[JiraUser] = None
    status: Optional[Status] = None
    labels: List[str] = Field(default_factory=list)
    components: List[Dict[str, Any]] = Field(default_factory=list)
    fix_versions: List[Dict[str, Any]] = Field(default_factory=list, alias="fixVersions")
    created: Optional[datetime] = None
    updated: Optional[datetime] = None
    resolution: Optional[Dict[str, Any]] = None
    
    # Custom fields will be added dynamically
    custom_fields: Dict[str, Any] = Field(default_factory=dict)
    
    class Config:
        populate_by_name = True
        extra = "allow"  # Allow custom fields


class Issue(BaseModel):
    """JIRA issue."""

    id: str
    key: str
    self: Optional[str] = None  # URL to issue
    fields: IssueFields
    
    class Config:
        populate_by_name = True


class SearchResult(BaseModel):
    """JIRA search results."""

    start_at: int = Field(alias="startAt")
    max_results: int = Field(alias="maxResults")
    total: int
    issues: List[Issue]
    
    class Config:
        populate_by_name = True
