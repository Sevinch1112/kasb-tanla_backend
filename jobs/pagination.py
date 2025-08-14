"""
Jobs app uchun custom pagination klasslar
"""
from rest_framework.pagination import PageNumberPagination, LimitOffsetPagination
from rest_framework.response import Response
from collections import OrderedDict


class JobPageNumberPagination(PageNumberPagination):
    """
    Kasblar uchun sahifalash (page-based)
    """
    page_size = 20
    page_size_query_param = 'page_size'
    max_page_size = 100
    page_query_param = 'page'
    
    def get_paginated_response(self, data):
        return Response(OrderedDict([
            ('count', self.page.paginator.count),
            ('total_pages', self.page.paginator.num_pages),
            ('current_page', self.page.number),
            ('page_size', self.get_page_size(self.request)),
            ('next', self.get_next_link()),
            ('previous', self.get_previous_link()),
            ('results', data)
        ]))


class JobLimitOffsetPagination(LimitOffsetPagination):
    """
    Kasblar uchun sahifalash (offset-based)
    """
    default_limit = 20
    limit_query_param = 'limit'
    offset_query_param = 'offset'
    max_limit = 100
    
    def get_paginated_response(self, data):
        return Response(OrderedDict([
            ('count', self.count),
            ('limit', self.limit),
            ('offset', self.offset),
            ('next', self.get_next_link()),
            ('previous', self.get_previous_link()),
            ('results', data)
        ]))


class JobCursorPagination(PageNumberPagination):
    """
    Kasblar uchun cursor-based pagination (katta ma'lumotlar uchun)
    """
    page_size = 20
    page_size_query_param = 'page_size'
    max_page_size = 50
    ordering = '-created_at'  # Cursor uchun saralash majburiy
    
    def get_paginated_response(self, data):
        return Response(OrderedDict([
            ('count', self.page.paginator.count),
            ('next', self.get_next_link()),
            ('previous', self.get_previous_link()),
            ('results', data),
            ('page_info', {
                'has_next': self.page.has_next(),
                'has_previous': self.page.has_previous(),
                'current_page': self.page.number,
                'total_pages': self.page.paginator.num_pages,
            })
        ]))
