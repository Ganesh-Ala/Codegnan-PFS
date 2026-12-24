def percentage(*marks, **kwargs):
    print(type(kwargs))
    print(kwargs)
    percent = sum(marks) / len(marks)
    kwargs['percentage'] = percent
    return kwargs

res = percentage(89, 67, 87, name = 'Ganesh', batch = 'PFS-72')
print(res)

