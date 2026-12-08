from typing import Literal, Optional

from pydantic import BaseModel, Field


class ComplaintData(BaseModel):
    customer_name: Optional[str] = Field(
        default=None, description="Full name of the customer"
    )
    email: Optional[str] = Field(
        default=None, description="Customer email address"
    )
    phone_number: Optional[str] = Field(
        default=None, description="Customer phone number"
    )
    complaint_category: Optional[str] = Field(
        default=None, description="Short category of the complaint"
    )
    issue_description: str = Field(
        description="Short summary of the customer's issue"
    )
    resolution_provided: Optional[str] = Field(
        default=None, description="Resolution given so far, if any"
    )
    is_complaint: bool = Field(
        description="True if the document is a customer complaint"
    )
    escalation_required: bool = Field(
        description="True if the case must be escalated"
    )
    supporting_document_available: bool = Field(
        description="True if a supporting document is available"
    )
    case_status: Literal[
        "Open", "Pending", "Under Review", "Escalated", "Resolved"
    ] = Field(description="Overall status of the case")