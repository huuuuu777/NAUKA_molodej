from sqlalchemy.orm import Session
from sqlalchemy import select
from src.models.research_project import ResearchProject
from src.services.project_permission_service import ProjectPermissionService
from src.models.role import Role
from src.models.user import User
from fastapi import HTTPException

class ProjectService:

    @staticmethod
    def get_projects(
        db: Session,
        user_id: int,
    ):
        result = db.execute(
            select(ResearchProject).where(
                ResearchProject.owner_id == user_id
            )
        )

        return result.scalars().all()

    @staticmethod
    def get_project(
        db: Session,
        project_id: int,
        current_user: User,
    ):
        result = db.execute(
            select(ResearchProject).where(
                ResearchProject.id == project_id
            )
        )

        project = result.scalar_one_or_none()
    
        if not project:
            raise HTTPException(
                status_code=404,
                detail='Проект не найден'
            )
        

        if not ProjectPermissionService.can_view_project(current_user, project):
            raise HTTPException(
                status_code=403,
                detail='Недостаочно прав'
            )
        
        return project

    @staticmethod
    def create_project(
        db: Session,
        title: str,
        description: str,
        owner_id: int,
    ):
        project = ResearchProject(
            title=title,
            description=description,
            owner_id=owner_id,
        )

    

        db.add(project)

        db.commit()

        db.refresh(project)

        return project
    

    @staticmethod
    def delete_project(
        db: Session,
        project_id: int,
        current_user: User,
    ):
        result = db.execute(
            select(ResearchProject).where(
                ResearchProject.id == project_id,
            )
        )

        project = result.scalar_one_or_none()

        if not project:
            raise HTTPException(
                status_code=404,
                detail='Проект не найден'
            )

        if not ProjectPermissionService.can_delete_project(
            current_user, project
        ):
            raise HTTPException(
                status_code=404,
                detail='Не достаточно прав доступа'
            )
        
        db.delete(project)

        db.commit()

        return {
            'message': 'Проект удален'
            }           
    
    @staticmethod
    def update_project(
        db: Session,
        project_id: int,
        current_user: User,
        title: str,
        description: str,
    ):
        result = db.execute(
            select(ResearchProject).where(
                ResearchProject.id == project_id
            )
        )

        project = result.scalar_one_or_none()

        if not project:
            raise HTTPException(
                status_code=404,
                detail='Проект не найден'
            )

        if not ProjectPermissionService.can_edit_project(current_user, project):
            raise HTTPException(
                status_code=404,
                detail='Недостаточно прав для редактирования проекта'
            )
        
        project.title = title

        project.description = description

        db.commit()

        db.refresh(project)

        return project

    @staticmethod
    def get_student_projects(
        db: Session,
    ):
        result = db.execute(
            select(ResearchProject)
            .join(User, ResearchProject.owner_id == User.id)
            .join(Role, User.role_id == Role.id)
            .where(Role.name == 'student')
        )
        return result.scalars().all()


    @staticmethod
    def get_researcher_projects(
        db: Session,
    ):
        result = db.execute(
            select(ResearchProject)
            .join(User, ResearchProject.owner_id == User.id)
            .join(Role, User.role_id == Role.id)
            .where(Role.name == 'researcher')
        )

        return result.scalars().all()

