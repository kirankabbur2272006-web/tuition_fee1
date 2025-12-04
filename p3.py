import sys
if len(sys.argv)==4:
  tuition_fee=float(sys.argv[1])
  paid_amount=float(sys.argv[2])
  balance_amount=float(sys.argv[3])
else:
    print("no input given-using default values")
    tuition_fee=50000.0
    paid_amount=20000.0
    balance_amount=tuition_fee-paid_amount

    print("--FEES DASHBOARD--")
    print("tuition_fee:",tuition_fee)
    print("paid_amount:",paid_amount)
    print("balance_amount:",balance_amount)
