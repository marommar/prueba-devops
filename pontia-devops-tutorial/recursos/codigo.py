@app.post(
        "/accounts/{account_id}/movements",
        response_model=MovementRead,
        status_code=status.HTTP_201_CREATED,
        tags=["movements"],
    )
    def create_movement(account_id: int, payload: MovementCreate, db: Session = Depends(get_db)):
        account = db.get(Account, account_id)
        if account is None:
            raise HTTPException(status_code=404, detail="Cuenta no encontrada")

        amount = payload.amount.quantize(Decimal("0.01"))
        if payload.movement_type == "withdrawal" and account.balance < amount:
            raise HTTPException(status_code=409, detail="Saldo insuficiente")

        if payload.movement_type == "deposit":
            account.balance += amount
        else:
            account.balance -= amount

        movement = Movement(
            account_id=account_id,
            movement_type=payload.movement_type,
            amount=amount,
            description=payload.description,
        )
        db.add(movement)
        db.commit()
        db.refresh(movement)
        return movement

    @app.get("/accounts/{account_id}/movements", response_model=list[MovementRead], tags=["movements"])
    def list_movements(
        account_id: int,
        skip: int = Query(default=0, ge=0),
        limit: int = Query(default=100, ge=1, le=500),
        db: Session = Depends(get_db),
    ):
        if db.get(Account, account_id) is None:
            raise HTTPException(status_code=404, detail="Cuenta no encontrada")
        statement = (
            select(Movement)
            .where(Movement.account_id == account_id)
            .order_by(Movement.created_at.desc(), Movement.id.desc())
            .offset(skip)
            .limit(limit)
        )
        return db.scalars(statement).all()