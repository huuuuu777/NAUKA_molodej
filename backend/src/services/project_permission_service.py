from src.models.research_project import ResearchProject
from src.models.user import User


class ProjectPermissionService:
    @staticmethod
    def can_view_project(
        current_user: User,
        project: ResearchProject,
    ) -> bool:
        if project.owner_id == current_user.id:
            return True

        if (current_user.role is not None
                and current_user.role.name == 'teacher'
                and project.owner is not None
                and project.owner.role is not None
                and project.owner.role.name == 'student'):
        
                return True

        if (current_user.role is not None
                and current_user.role.name == 'researcher'
                and project.owner is not None
                and project.owner.role is not None
                and project.owner.role.name == 'researcher'):
    
                return True

        return False

    @staticmethod
    def can_edit_project(
          current_user: User,
          project: ResearchProject, 
        ) -> bool:
          if project.owner_id == current_user.id:
                return True
            
          return False

    @staticmethod
    def can_delete_project(
          current_user: User,
          project: ResearchProject,
    ) -> bool:
          if project.owner_id == current_user.id:
                return True 
          return False 