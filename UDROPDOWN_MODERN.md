# UDropdown - Modernisation complète inspirée de NuxtUI

## 🎯 Vue d'ensemble

Le widget `UDropdown` a été complètement modernisé pour offrir un menu déroulant riche en fonctionnalités, inspiré du composant Dropdown Menu de NuxtUI.

## ✨ Nouvelles fonctionnalités

### 1. **Icônes Lucide** 🎭

```python
dropdown = UDropdown(
    text='Actions',
    icon='zap',
    items=[
        {'label': 'Edit', 'icon': 'edit'},
        {'label': 'Delete', 'icon': 'trash-2'},
    ]
)
```

### 2. **Descriptions** 💬

```python
dropdown = UDropdown(
    text='Settings',
    items=[
        {
            'label': 'Profile',
            'icon': 'user',
            'description': 'Manage your profile'
        }
    ]
)
```

### 3. **Keyboard Shortcuts** ⌨️

```python
dropdown = UDropdown(
    text='File',
    items=[
        {'label': 'Save', 'icon': 'save', 'shortcut': 'Ctrl+S'}
    ]
)
```

### 4. **Dividers** ➖

```python
dropdown = UDropdown(
    text='Menu',
    items=[
        {'label': 'Option 1'},
        {'type': 'divider'},
        {'label': 'Option 2'},
    ]
)
```

### 5. **Disabled Items** 🚫

```python
dropdown = UDropdown(
    text='Actions',
    items=[
        {'label': 'Active', 'disabled': False},
        {'label': 'Disabled', 'disabled': True},
    ]
)
```

## 📋 API

```python
UDropdown(
    text='Menu',                      # Button text
    icon='',                          # Button icon
    items=[],                         # Menu items
    menu_width=dp(200),               # Menu width
    color='blue',                     # Button color
    # ... all UButton properties
)

# Item format
{
    'label': 'Item',                  # Required
    'icon': 'icon-name',              # Optional
    'description': 'Help text',       # Optional
    'shortcut': 'Ctrl+S',             # Optional
    'disabled': False,                # Optional
    'callback': function,             # Optional
}

# Divider
{'type': 'divider'}
```

## 🎨 Exemples

### Exemple 1: Menu simple

```python
dropdown = UDropdown(
    text='Options',
    items=[
        {'label': 'Option 1', 'callback': lambda: print("1")},
        {'label': 'Option 2', 'callback': lambda: print("2")},
    ]
)
```

### Exemple 2: Menu avec icônes et descriptions

```python
dropdown = UDropdown(
    text='Settings',
    icon='settings',
    items=[
        {
            'label': 'Profile',
            'icon': 'user',
            'description': 'Manage your profile',
            'callback': open_profile
        },
        {
            'label': 'Security',
            'icon': 'shield',
            'description': 'Security settings',
            'callback': open_security
        },
    ],
    menu_width=dp(250)
)
```

### Exemple 3: Menu avec raccourcis

```python
dropdown = UDropdown(
    text='File',
    items=[
        {'label': 'New', 'icon': 'file-plus', 'shortcut': 'Ctrl+N'},
        {'label': 'Open', 'icon': 'folder-open', 'shortcut': 'Ctrl+O'},
        {'label': 'Save', 'icon': 'save', 'shortcut': 'Ctrl+S'},
    ]
)
```

### Exemple 4: Menu avec dividers

```python
dropdown = UDropdown(
    text='Menu',
    items=[
        {'label': 'Dashboard', 'icon': 'home'},
        {'label': 'Analytics', 'icon': 'bar-chart'},
        {'type': 'divider'},
        {'label': 'Settings', 'icon': 'settings'},
        {'label': 'Logout', 'icon': 'log-out'},
    ]
)
```

## 🎯 Comparaison avec NuxtUI

| Fonctionnalité | NuxtUI | UDropdown |
| -------------- | ------ | --------- |
| Icônes         | ✅     | ✅        |
| Descriptions   | ✅     | ✅        |
| Shortcuts      | ✅     | ✅        |
| Dividers       | ✅     | ✅        |
| Disabled items | ✅     | ✅        |
| Hover effects  | ✅     | ✅        |

## 📚 Ressources

- [Documentation NuxtUI Dropdown](https://ui.nuxt.com/components/dropdown)
- [Lucide Icons](https://lucide.dev/)
- [Test file](test_dropdown_modern.py)
