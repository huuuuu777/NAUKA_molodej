from fastapi import APIRouter
from sqlalchemy.orm import Session

from src.database.database import get_db
from src.schemas.project import ProjectCreateSchema
from src.services.project_service import ProjectService
from src.schemas.project_update import ProjectUpdateSchema
from src.core.dependencies import get_current_user, require_role
from src.models.user import User
from src.models.role import Role
from fastapi import Depends


router = APIRouter(
    prefix='/projects',
    tags=['Projects']
)

@router.get('/')
def get_projects(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return ProjectService.get_projects(
        db=db,
        user_id=current_user.id,
    )

@router.get('/students')
def get_student_projects(
    db: Session = Depends(get_db),
    _: User = Depends(require_role('teacher')),
):
    return ProjectService.get_student_projects(
        db=db,
    )
@router.get('/researchers')
def get_researcher_projects(
    db: Session = Depends(get_db),
    _: User = Depends(require_role('researcher')),
):
    return ProjectService.get_researcher_projects(
        db=db
    )
        
    

@router.get('/{project_id}')
def get_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return ProjectService.get_project(
        db=db,
        project_id=project_id,
        current_user=current_user,
    )



@router.post('/')
def create_project(
    project: ProjectCreateSchema,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(
        'student',
        'teacher',
        'researcher'
    ))
    ):
    return ProjectService.create_project(
        db=db,
        title=project.title,
        description=project.description,
        owner_id=current_user.id,
    )

@router.delete('/{project_id}')
def delete_project(
    project_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(
        'student',
        'teacher',
        'researcher'
    )),
):
    return ProjectService.delete_project(
        db=db,
        project_id=project_id,
        current_user=current_user
    )

@router.put('/{project_id}')
def update_project(
    project_id: int,
    project: ProjectUpdateSchema,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role(
        'student',
        'teacher',
        'researcher'
    )),
):
    return ProjectService.update_project(
        db=db,
        current_user=current_user,
        project_id=project_id,
        title=project.title,
        description=project.description,
    )



