from fastapi import APIRouter
from models import Applicant, ApplicationDetails
from functions import *

router = APIRouter()


# -------- APPLICANT ROUTES --------

@router.get("/applicants")
def get_all_applicants():
    return get_all_applicants_db()


@router.get("/applicants/{id}")
def get_applicant_by_id(id: int):
    return get_applicant_by_id_db(id)


@router.post("/applicants")
def create_applicant(app: Applicant):

    new_id = create_applicant_db(app)

    return {
        "message": "Applicant Added Successfully",
        "id": new_id
    }


@router.put("/applicants/{id}")
def update_applicant(id: int, app: Applicant):
    update_applicant_db(id, app)
    return {"message": "Applicant Updated Successfully"}


@router.delete("/applicants/{id}")
def delete_applicant(id: int):
    delete_applicant_db(id)
    return {"message": "Applicant Deleted Successfully"}


# -------- COMPANY DETAILS ROUTES --------

from fastapi import Request

@router.post("/applications")
def add_application(app: ApplicationDetails):
    add_application_db(app)
    return {"message": "Company Details Added Successfully"}



@router.put("/applications/{applicant_id}")
def update_application(applicant_id: int, app: ApplicationDetails):
    update_application_db(applicant_id, app)
    return {"message": "Company Details Updated Successfully"}


@router.delete("/applications/{applicant_id}")
def delete_application(applicant_id: int):
    delete_application_db(applicant_id)
    return {"message": "Company Details Deleted Successfully"}


# -------- COMBINED DATA ROUTE --------

@router.get("/combined")
def get_combined_data():
    return get_combined_data_db()
