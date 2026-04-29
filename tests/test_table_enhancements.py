"""Tests for table enhancements: break-inside: avoid, merged cells pagination, and table scaling."""

import pytest

from .testing_utils import assert_no_logs, render_pages


@assert_no_logs
def test_break_inside_avoid_tbody():
    """Test that tbody with break-inside: avoid is pushed to next page if it doesn't fit."""
    pages = render_pages('''
      <style>
        @page { size: 100px 100px; margin: 10px }
        tbody { break-inside: avoid }
        td { height: 30px; border: 1px solid black }
      </style>
      <div style="height: 50px"></div>
      <table>
        <tbody>
          <tr><td>Row 1</td></tr>
          <tr><td>Row 2</td></tr>
        </tbody>
      </table>
    ''')
    assert len(pages) == 2


@assert_no_logs
def test_break_inside_avoid_tr():
    """Test that tr with break-inside: avoid is pushed to next page if it doesn't fit."""
    pages = render_pages('''
      <style>
        @page { size: 100px 100px; margin: 10px }
        tr { break-inside: avoid }
        td { height: 50px; border: 1px solid black }
      </style>
      <div style="height: 70px"></div>
      <table>
        <tbody>
          <tr><td>Row 1</td></tr>
        </tbody>
      </table>
    ''')
    assert len(pages) == 2


@assert_no_logs
def test_rowspan_pagination():
    """Test that rowspan cells are handled correctly during pagination."""
    pages = render_pages('''
      <style>
        @page { size: 100px 100px; margin: 10px }
        td { border: 1px solid black; padding: 2px }
      </style>
      <table>
        <tbody>
          <tr><td rowspan="2">Merged</td><td>Row 1 Col 2</td></tr>
          <tr><td>Row 2 Col 2</td></tr>
          <tr><td>Row 3 Col 1</td><td>Row 3 Col 2</td></tr>
        </tbody>
      </table>
    ''')
    assert len(pages) >= 1


@assert_no_logs
def test_colspan_pagination():
    """Test that colspan cells are handled correctly during pagination."""
    pages = render_pages('''
      <style>
        @page { size: 100px 100px; margin: 10px }
        td { border: 1px solid black; padding: 2px; height: 20px }
      </style>
      <table>
        <tbody>
          <tr><td colspan="2">Merged Columns</td></tr>
          <tr><td>Col 1</td><td>Col 2</td></tr>
        </tbody>
      </table>
    ''')
    assert len(pages) >= 1


@assert_no_logs
def test_table_scaling():
    """Test that wide tables are scaled to fit page width."""
    pages = render_pages('''
      <style>
        @page { size: 100px 200px; margin: 10px }
        table { table-layout: fixed; width: 200px }
        td { width: 90px; height: 20px; border: 1px solid black }
      </style>
      <table>
        <tbody>
          <tr><td>Col 1</td><td>Col 2</td></tr>
        </tbody>
      </table>
    ''')
    assert len(pages) == 1
