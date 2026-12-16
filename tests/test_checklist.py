def test_steps():
    from deploy_ops.checklist import steps
    assert "broadcast" in steps()
