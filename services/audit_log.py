from sqlalchemy.orm import Session
from models.audit_log import AuditLog


# =========================
# CREATE LOG (ONLY ONE FUNCTION)
# =========================

def log_event(
    db: Session,
    user_id: int | None,
    action: str,
    entity: str,
    description: str | None = None
):
    log = AuditLog(
        user_id=user_id,
        action=action,
        entity=entity,
        description=description
    )

    db.add(log)
    db.commit()
    db.refresh(log)
    return log


# =========================
# READ ALL AUDIT LOGS
# =========================

def get_all_logs(db: Session):
    return db.query(AuditLog).order_by(AuditLog.id.desc()).all()


# =========================
# FILTER BY ACTION
# =========================

def get_by_action(db: Session, action: str):
    return db.query(AuditLog).filter(AuditLog.action == action).all()


# =========================
# FILTER BY USER
# =========================

def get_by_user(db: Session, user_id: int):
    return db.query(AuditLog).filter(AuditLog.user_id == user_id).all()


# =========================
# FILTER BY MODULE
# =========================

def get_by_module(db: Session, entity_type: str):
    return db.query(AuditLog).filter(
        AuditLog.entity == entity_type
    ).all()