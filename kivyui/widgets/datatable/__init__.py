"""
UDataTable V4 - Widget de tableau de données modulaire
Inspiré de NuxtUI Table
"""

from .table import UDataTable
from .components import (
    SelectCheckbox,
    DataTableActionButton,
    DataTableCell,
    DataTableHeaderCell,
    DataTableRow,
    DataTableHeader,
    PaginationButton,
)

__all__ = [
    'UDataTable',
    'SelectCheckbox',
    'DataTableActionButton',
    'DataTableCell',
    'DataTableHeaderCell',
    'DataTableRow',
    'DataTableHeader',
    'PaginationButton',
]
