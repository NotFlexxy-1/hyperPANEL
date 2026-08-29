"""Recovered from Py-Fuscate payload.

Scaffolding (imports, literal top-level constants, function names,
argument names, decorator chains) was reconstructed from the marshaled
bytecode and is exact. Function bodies come from Decompyle++ (pycdc);
any 'WARNING: Decompyle incomplete' marker below is emitted verbatim
by the decompiler and marks regions it could not translate. Nothing
has been invented in those places.
"""

import os
import pty
import random
import select
import string
import struct
import subprocess
import sqlite3
import hashlib
import secrets
import time
import json
import io
import tempfile
import uuid
import threading
import base64
import psutil
import zoneinfo
from datetime import datetime
from functools import wraps
from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify, Response
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
import http.client
import socket as _socket
import re
EMBEDDED_CSS = (
    "@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;6"
    "00;700;800;900&family=JetBrains+Mono:wght@400;500&display=swap');\n\n* { margin:"
    ' 0; padding: 0; box-sizing: border-box; }\n\n:root {\n    --bg: #09090b;\n    --bg'
    '-elevated: #18181b;\n    --bg-card: #1c1c21;\n    --bg-hover: #27272a;\n    --bg-'
    'input: #0f0f12;\n    --border: #27272a;\n    --border-focus: #3f3f46;\n    --text'
    ': #fafafa;\n    --text-muted: #a1a1aa;\n    --text-dim: #71717a;\n    --accent: #'
    'ffffff;\n    --accent-hover: #e4e4e7;\n    --accent-glow: rgba(255, 255, 255, 0.'
    '15);\n    --green: #22c55e;\n    --green-bg: rgba(34, 197, 94, 0.12);\n    --red:'
    ' #ef4444;\n    --red-bg: rgba(239, 68, 68, 0.12);\n    --yellow: #eab308;\n    --'
    'yellow-bg: rgba(234, 179, 8, 0.12);\n    --orange: #f97316;\n    --orange-bg: rg'
    'ba(249, 115, 22, 0.12);\n    --radius: 8px;\n    --radius-lg: 12px;\n    --sideba'
    "r-w: 220px;\n}\n\nhtml { scroll-behavior: smooth; }\n\nbody {\n    font-family: 'Int"
    "er', -apple-system, BlinkMacSystemFont, sans-serif;\n    background: var(--bg);"
    '\n    color: var(--text);\n    line-height: 1.6;\n    -webkit-font-smoothing: ant'
    'ialiased;\n    min-height: 100vh;\n}\n\n/* ===== LAYOUT ===== */\n.app-layout {\n   '
    ' display: flex;\n    min-height: 100vh;\n}\n\n/* ===== SIDEBAR ===== */\n.sidebar {'
    '\n    width: var(--sidebar-w);\n    background: var(--bg-elevated);\n    border-r'
    'ight: 1px solid var(--border);\n    position: fixed;\n    top: 0;\n    left: 0;\n '
    '   bottom: 0;\n    display: flex;\n    flex-direction: column;\n    z-index: 50;\n'
    '    overflow-y: auto;\n}\n\n.sidebar-logo {\n    display: flex;\n    align-items: c'
    'enter;\n    gap: 10px;\n    padding: 16px 18px;\n    border-bottom: 1px solid var'
    '(--border);\n    text-decoration: none;\n    color: var(--text);\n    font-size: '
    '15px;\n    font-weight: 700;\n}\n\n.sidebar-logo svg {\n    width: 24px;\n    height'
    ': 24px;\n    color: var(--text);\n}\n\n.sidebar-section {\n    padding: 16px 0 4px;'
    '\n}\n\n.sidebar-section-label {\n    font-size: 10px;\n    font-weight: 600;\n    co'
    'lor: var(--text-dim);\n    text-transform: uppercase;\n    letter-spacing: 0.8px'
    ';\n    padding: 0 18px;\n    margin-bottom: 4px;\n}\n\n.sidebar-link {\n    display:'
    ' flex;\n    align-items: center;\n    gap: 10px;\n    padding: 8px 18px;\n    font'
    '-size: 13px;\n    font-weight: 500;\n    color: var(--text-muted);\n    text-deco'
    'ration: none;\n    transition: all 0.12s ease;\n    position: relative;\n}\n\n.side'
    'bar-link:hover {\n    color: var(--text);\n    background: var(--bg-hover);\n}\n\n.'
    'sidebar-link.active {\n    color: #09090b;\n    background: var(--accent);\n    b'
    'order-radius: 0;\n}\n\n.sidebar-link.active svg {\n    color: #09090b;\n}\n\n.sidebar'
    '-link svg {\n    width: 18px;\n    height: 18px;\n    flex-shrink: 0;\n    color: '
    'var(--text-dim);\n}\n\n.sidebar-link.active ~ .sidebar-link svg,\n.sidebar-link:ho'
    'ver svg {\n    color: inherit;\n}\n\n.sidebar-badge {\n    margin-left: auto;\n    b'
    'ackground: var(--red);\n    color: white;\n    font-size: 10px;\n    font-weight:'
    ' 600;\n    padding: 1px 6px;\n    border-radius: 10px;\n    min-width: 18px;\n    '
    'text-align: center;\n}\n\n.sidebar-footer {\n    margin-top: auto;\n    padding: 12'
    'px 18px;\n    border-top: 1px solid var(--border);\n    font-size: 11px;\n    col'
    'or: var(--text-dim);\n}\n\n/* ===== MAIN ===== */\n.main-content {\n    flex: 1;\n  '
    '  margin-left: var(--sidebar-w);\n    display: flex;\n    flex-direction: column'
    ';\n    min-height: 100vh;\n}\n\n/* ===== TOPBAR ===== */\n.topbar {\n    height: 52p'
    'x;\n    background: rgba(9, 9, 11, 0.85);\n    backdrop-filter: blur(12px);\n    '
    'border-bottom: 1px solid var(--border);\n    display: flex;\n    align-items: ce'
    'nter;\n    justify-content: space-between;\n    padding: 0 24px;\n    position: s'
    'ticky;\n    top: 0;\n    z-index: 40;\n}\n\n.topbar-title {\n    font-size: 14px;\n  '
    '  font-weight: 600;\n}\n\n.topbar-right {\n    display: flex;\n    align-items: cen'
    'ter;\n    gap: 12px;\n}\n\n.topbar-bell {\n    position: relative;\n    background: '
    'none;\n    border: none;\n    color: var(--text-muted);\n    cursor: pointer;\n   '
    ' padding: 4px;\n    border-radius: 6px;\n    display: flex;\n    align-items: cen'
    'ter;\n    justify-content: center;\n}\n\n.topbar-bell:hover {\n    background: var('
    '--bg-hover);\n    color: var(--text);\n}\n\n.topbar-bell svg { width: 18px; height'
    ': 18px; }\n\n.topbar-bell .badge {\n    position: absolute;\n    top: 0;\n    right'
    ': 0;\n    width: 8px;\n    height: 8px;\n    background: var(--red);\n    border-r'
    'adius: 50%;\n    border: 2px solid var(--bg);\n}\n\n.topbar-user {\n    display: fl'
    'ex;\n    align-items: center;\n    gap: 8px;\n    text-decoration: none;\n    colo'
    'r: var(--text);\n}\n\n.topbar-avatar {\n    width: 32px;\n    height: 32px;\n    bor'
    'der-radius: 50%;\n    background: var(--accent);\n    display: flex;\n    align-i'
    'tems: center;\n    justify-content: center;\n    font-size: 13px;\n    font-weigh'
    't: 600;\n    color: #09090b;\n}\n\n.topbar-user-info {\n    line-height: 1.3;\n}\n\n.t'
    'opbar-user-name {\n    font-size: 13px;\n    font-weight: 500;\n    display: bloc'
    'k;\n}\n\n.topbar-user-role {\n    font-size: 11px;\n    color: var(--text-dim);\n   '
    ' display: block;\n}\n\n/* ===== PAGE ===== */\n.page {\n    flex: 1;\n    padding: 2'
    '4px;\n    position: relative;\n}\n\n.page-bg {\n    position: fixed;\n    top: 0;\n  '
    '  left: var(--sidebar-w);\n    right: 0;\n    bottom: 0;\n    background-size: co'
    'ver;\n    background-position: center;\n    opacity: 0.12;\n    pointer-events: n'
    'one;\n    z-index: 0;\n}\n\n.page > * { position: relative; z-index: 1; }\n\n/* ===='
    '= BREADCRUMBS ===== */\n.breadcrumbs {\n    display: flex;\n    align-items: cent'
    'er;\n    gap: 6px;\n    font-size: 12px;\n    color: var(--text-dim);\n    margin-'
    'bottom: 8px;\n}\n\n.breadcrumbs a {\n    color: var(--text-dim);\n    text-decorati'
    'on: none;\n}\n\n.breadcrumbs a:hover { color: var(--text-muted); }\n.breadcrumbs .'
    'sep { color: var(--text-dim); }\n.breadcrumbs .current { color: var(--text-mute'
    'd); }\n\n/* ===== PAGE HEADER ===== */\n.page-header {\n    display: flex;\n    ali'
    'gn-items: flex-start;\n    justify-content: space-between;\n    margin-bottom: 2'
    '4px;\n}\n\n.page-header h1 {\n    font-size: 22px;\n    font-weight: 700;\n    lette'
    'r-spacing: -0.5px;\n}\n\n.page-header-sub {\n    font-size: 13px;\n    color: var(-'
    '-text-dim);\n    margin-top: 2px;\n}\n\n/* ===== STAT CARDS ===== */\n.stat-cards {'
    '\n    display: grid;\n    grid-template-columns: repeat(4, 1fr);\n    gap: 12px;\n'
    '    margin-bottom: 20px;\n}\n\n.stat-card {\n    background: var(--bg-card);\n    b'
    'order: 1px solid var(--border);\n    border-radius: var(--radius-lg);\n    paddi'
    'ng: 16px;\n    display: flex;\n    align-items: center;\n    gap: 14px;\n}\n\n.stat-'
    'icon {\n    width: 42px;\n    height: 42px;\n    border-radius: 10px;\n    display'
    ': flex;\n    align-items: center;\n    justify-content: center;\n    flex-shrink:'
    ' 0;\n}\n\n.stat-icon svg { width: 20px; height: 20px; }\n\n.stat-icon.blue { backgr'
    'ound: rgba(255, 255, 255, 0.08); color: var(--text); }\n.stat-icon.green { back'
    'ground: var(--green-bg); color: var(--green); }\n.stat-icon.yellow { background'
    ': var(--yellow-bg); color: var(--yellow); }\n.stat-icon.red { background: var(-'
    '-red-bg); color: var(--red); }\n.stat-icon.orange { background: var(--orange-bg'
    '); color: var(--orange); }\n\n.stat-info .stat-label {\n    font-size: 11px;\n    '
    'font-weight: 500;\n    color: var(--text-dim);\n    text-transform: uppercase;\n '
    '   letter-spacing: 0.5px;\n}\n\n.stat-info .stat-value {\n    font-size: 24px;\n   '
    ' font-weight: 700;\n    letter-spacing: -0.5px;\n    line-height: 1.2;\n}\n\n/* ==='
    '== SEARCH BAR ===== */\n.search-bar {\n    display: flex;\n    gap: 10px;\n    mar'
    'gin-bottom: 20px;\n}\n\n.search-input {\n    flex: 1;\n    padding: 9px 14px;\n    f'
    'ont-size: 13px;\n    font-family: inherit;\n    color: var(--text);\n    backgrou'
    'nd: var(--bg-input);\n    border: 1px solid var(--border);\n    border-radius: v'
    'ar(--radius);\n    outline: none;\n    transition: border-color 0.15s;\n}\n\n.searc'
    'h-input::placeholder { color: var(--text-dim); }\n.search-input:focus { border-'
    'color: var(--accent); box-shadow: 0 0 0 3px rgba(255,255,255,0.1); }\n\n.search-'
    'select {\n    padding: 9px 32px 9px 12px;\n    font-size: 13px;\n    font-family:'
    ' inherit;\n    color: var(--text-muted);\n    background: var(--bg-input);\n    b'
    'order: 1px solid var(--border);\n    border-radius: var(--radius);\n    outline:'
    ' none;\n    cursor: pointer;\n    appearance: none;\n    background-image: url("d'
    "ata:image/svg+xml,%3Csvg width='12' height='8' viewBox='0 0 12 8' fill='none' "
    "xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M1 1.5L6 6.5L11 1.5' stroke='%"
    "2371717a' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'/%3"
    'E%3C/svg%3E");\n    background-repeat: no-repeat;\n    background-position: righ'
    't 10px center;\n}\n\n.search-select:focus { border-color: var(--accent); }\n\n/* =='
    '=== BUTTONS ===== */\n.btn {\n    display: inline-flex;\n    align-items: center;'
    '\n    justify-content: center;\n    gap: 6px;\n    padding: 8px 16px;\n    font-si'
    'ze: 13px;\n    font-weight: 500;\n    font-family: inherit;\n    border: none;\n  '
    '  border-radius: var(--radius);\n    cursor: pointer;\n    transition: all 0.15s'
    ' ease;\n    text-decoration: none;\n    white-space: nowrap;\n    line-height: 1.'
    '4;\n}\n\n.btn svg { flex-shrink: 0; }\n\n.btn-primary { background: var(--accent); '
    'color: #09090b; }\n.btn-primary:hover { background: var(--accent-hover); box-sh'
    'adow: 0 0 0 1px rgba(255, 255, 255, 0.3), 0 2px 8px rgba(255, 255, 255, 0.25);'
    ' }\nbody.light .btn-primary { color: #ffffff; }\n\n.btn-green { background: var(-'
    '-green); color: white; }\n.btn-green:hover { background: #16a34a; }\n\n.btn-red {'
    ' background: var(--red); color: white; }\n.btn-red:hover { background: #dc2626;'
    ' }\n\n.btn-yellow { background: var(--yellow); color: #000; }\n.btn-yellow:hover '
    '{ background: #ca8a04; }\n\n.btn-ghost { background: transparent; color: var(--t'
    'ext-muted); border: 1px solid var(--border); }\n.btn-ghost:hover { background: '
    'var(--bg-hover); color: var(--text); border-color: var(--border-focus); }\n\n.bt'
    'n-sm { padding: 5px 10px; font-size: 12px; border-radius: 6px; }\n.btn-lg { pad'
    'ding: 10px 20px; font-size: 14px; }\n\n/* ===== CARDS ===== */\n.card {\n    backg'
    'round: var(--bg-card);\n    border: 1px solid var(--border);\n    border-radius:'
    ' var(--radius-lg);\n    padding: 20px;\n}\n\n.card-header {\n    display: flex;\n   '
    ' align-items: center;\n    justify-content: space-between;\n    margin-bottom: 1'
    '6px;\n}\n\n.card-title {\n    font-size: 14px;\n    font-weight: 600;\n    display: '
    'flex;\n    align-items: center;\n    gap: 8px;\n}\n\n.card-title svg { width: 18px;'
    ' height: 18px; color: var(--text); }\n\n/* ===== FORMS ===== */\n.form-group { ma'
    'rgin-bottom: 16px; }\n\n.form-group label {\n    display: block;\n    font-size: 1'
    '3px;\n    font-weight: 500;\n    color: var(--text-muted);\n    margin-bottom: 6p'
    'x;\n}\n\n.form-row {\n    display: grid;\n    grid-template-columns: 1fr 1fr;\n    g'
    'ap: 12px;\n}\n\n.form-control {\n    width: 100%;\n    padding: 9px 12px;\n    font-'
    'size: 14px;\n    font-family: inherit;\n    color: var(--text);\n    background: '
    'var(--bg-input);\n    border: 1px solid var(--border);\n    border-radius: var(-'
    '-radius);\n    outline: none;\n    transition: all 0.15s ease;\n}\n\n.form-control:'
    ':placeholder { color: var(--text-dim); }\n.form-control:focus { border-color: v'
    'ar(--accent); box-shadow: 0 0 0 3px rgba(255,255,255,0.08); }\n\nselect.form-con'
    'trol {\n    cursor: pointer;\n    appearance: none;\n    background-image: url("d'
    "ata:image/svg+xml,%3Csvg width='12' height='8' viewBox='0 0 12 8' fill='none' "
    "xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M1 1.5L6 6.5L11 1.5' stroke='%"
    "2371717a' stroke-width='1.5' stroke-linecap='round' stroke-linejoin='round'/%3"
    'E%3C/svg%3E");\n    background-repeat: no-repeat;\n    background-position: righ'
    't 12px center;\n    padding-right: 36px;\n}\n\n.checkbox-row {\n    display: flex;\n'
    '    align-items: center;\n    gap: 8px;\n    font-size: 13px;\n    color: var(--t'
    'ext-muted);\n}\n\n.checkbox-row input[type="checkbox"] {\n    width: 16px;\n    hei'
    'ght: 16px;\n    accent-color: var(--accent);\n}\n\n/* ===== ALERTS ===== */\n.alert'
    ' {\n    padding: 10px 14px;\n    border-radius: var(--radius);\n    font-size: 13'
    'px;\n    margin-bottom: 16px;\n    display: flex;\n    align-items: center;\n    g'
    'ap: 8px;\n}\n\n.alert-success { background: var(--green-bg); border: 1px solid rg'
    'ba(34, 197, 94, 0.2); color: var(--green); }\n.alert-error { background: var(--'
    'red-bg); border: 1px solid rgba(239, 68, 68, 0.2); color: var(--red); }\n\n/* =='
    '=== TABLE ===== */\n.table-wrap {\n    overflow-x: auto;\n    border: 1px solid v'
    'ar(--border);\n    border-radius: var(--radius-lg);\n}\n\ntable { width: 100%; bor'
    'der-collapse: collapse; font-size: 13px; }\n\nthead { background: var(--bg-eleva'
    'ted); }\n\nth {\n    text-align: left;\n    padding: 10px 14px;\n    font-weight: 5'
    '00;\n    color: var(--text-dim);\n    font-size: 11px;\n    text-transform: upper'
    'case;\n    letter-spacing: 0.5px;\n    border-bottom: 1px solid var(--border);\n}'
    '\n\ntd { padding: 10px 14px; color: var(--text-muted); border-bottom: 1px solid '
    'var(--border); }\ntr:last-child td { border-bottom: none; }\ntr:hover td { backg'
    'round: rgba(255,255,255,0.02); }\n\n/* ===== STATUS ===== */\n.status {\n    displ'
    'ay: inline-flex;\n    align-items: center;\n    gap: 5px;\n    font-size: 11px;\n '
    '   font-weight: 500;\n    padding: 3px 8px;\n    border-radius: 100px;\n}\n\n.statu'
    's-dot {\n    width: 6px;\n    height: 6px;\n    border-radius: 50%;\n}\n\n.status-ru'
    'nning { background: var(--green-bg); color: var(--green); border: 1px solid rg'
    'ba(34, 197, 94, 0.2); }\n.status-running .status-dot { background: var(--green)'
    '; box-shadow: 0 0 6px var(--green); }\n.status-stopped { background: var(--red-'
    'bg); color: var(--red); border: 1px solid rgba(239, 68, 68, 0.2); }\n.status-st'
    'opped .status-dot { background: var(--red); }\n.status-creating { background: v'
    'ar(--yellow-bg); color: var(--yellow); border: 1px solid rgba(234, 179, 8, 0.2'
    '); }\n.status-creating .status-dot { background: var(--yellow); animation: puls'
    'e 1.5s ease infinite; }\n.status-online { background: var(--green-bg); color: v'
    'ar(--green); border: 1px solid rgba(34, 197, 94, 0.2); }\n\n@keyframes pulse { 0'
    '%, 100% { opacity: 1; } 50% { opacity: 0.4; } }\n\n/* ===== MODAL ===== */\n.moda'
    'l-bg {\n    position: fixed;\n    inset: 0;\n    background: rgba(0,0,0,0.7);\n   '
    ' backdrop-filter: blur(4px);\n    display: none;\n    align-items: center;\n    j'
    'ustify-content: center;\n    z-index: 200;\n    padding: 20px;\n}\n\n.modal-bg.acti'
    've { display: flex; }\n\n.modal {\n    background: var(--bg-card);\n    border: 1p'
    'x solid var(--border);\n    border-radius: var(--radius-lg);\n    width: 100%;\n '
    '   max-width: 420px;\n    padding: 24px;\n    box-shadow: 0 4px 24px rgba(0,0,0,'
    '0.5);\n}\n\n.modal-top {\n    display: flex;\n    align-items: center;\n    justify-'
    'content: space-between;\n    margin-bottom: 20px;\n}\n\n.modal-top h2 { font-size:'
    ' 15px; font-weight: 600; }\n\n.modal-x {\n    background: none;\n    border: none;'
    '\n    color: var(--text-dim);\n    font-size: 18px;\n    cursor: pointer;\n    pad'
    'ding: 4px;\n    line-height: 1;\n    border-radius: 4px;\n}\n\n.modal-x:hover { col'
    'or: var(--text-muted); background: var(--bg-hover); }\n\n/* ===== AUTH ===== */\n'
    '.auth-page {\n    display: flex;\n    align-items: center;\n    justify-content: '
    'center;\n    min-height: 100vh;\n    padding: 20px;\n}\n\n.auth-card {\n    backgrou'
    'nd: var(--bg-card);\n    border: 1px solid var(--border);\n    border-radius: va'
    'r(--radius-lg);\n    padding: 32px;\n    width: 100%;\n    max-width: 380px;\n}\n\n.'
    'auth-card h2 { font-size: 18px; font-weight: 700; margin-bottom: 4px; }\n\n.auth'
    '-sub {\n    font-size: 13px;\n    color: var(--text-dim);\n    margin-bottom: 24p'
    'x;\n}\n\n.auth-footer {\n    text-align: center;\n    font-size: 13px;\n    color: v'
    'ar(--text-dim);\n    margin-top: 16px;\n}\n\n.auth-footer a { color: var(--text); '
    'text-decoration: none; font-weight: 500; }\n.auth-footer a:hover { text-decorat'
    'ion: underline; }\n\n/* ===== EMPTY STATE ===== */\n.empty-state {\n    text-align'
    ': center;\n    padding: 60px 20px;\n}\n\n.empty-icon {\n    width: 64px;\n    height'
    ': 64px;\n    margin: 0 auto 16px;\n    background: var(--bg-hover);\n    border-r'
    'adius: 16px;\n    display: flex;\n    align-items: center;\n    justify-content: '
    'center;\n    color: var(--text-dim);\n}\n\n.empty-icon svg { width: 28px; height: '
    '28px; }\n\n.empty-state h3 {\n    font-size: 15px;\n    font-weight: 600;\n    colo'
    'r: var(--text-muted);\n    margin-bottom: 6px;\n}\n\n.empty-state p {\n    font-siz'
    'e: 13px;\n    color: var(--text-dim);\n    margin-bottom: 20px;\n}\n\n/* ===== INFO'
    ' LIST ===== */\n.info-list { display: flex; flex-direction: column; }\n\n.info-it'
    'em {\n    display: flex;\n    align-items: center;\n    justify-content: space-be'
    'tween;\n    padding: 10px 0;\n    border-bottom: 1px solid var(--border);\n    fo'
    'nt-size: 13px;\n}\n\n.info-item:last-child { border-bottom: none; }\n.info-label {'
    ' color: var(--text-dim); }\n.info-value { color: var(--text-muted); font-family'
    ": 'JetBrains Mono', monospace; font-size: 12px; }\n\n/* ===== VPS SPEC BAR ====="
    ' */\n.spec-bars { display: flex; flex-direction: column; gap: 10px; margin-top:'
    ' 12px; }\n\n.spec-bar-row {\n    display: flex;\n    align-items: center;\n    just'
    'ify-content: space-between;\n    font-size: 12px;\n}\n\n.spec-bar-label { color: v'
    'ar(--text-dim); font-weight: 500; }\n.spec-bar-value { color: var(--text-muted)'
    "; font-family: 'JetBrains Mono', monospace; }\n\n.spec-bar-track {\n    height: 4"
    'px;\n    background: var(--bg);\n    border-radius: 2px;\n    margin-top: 4px;\n  '
    '  overflow: hidden;\n}\n\n.spec-bar-fill {\n    height: 100%;\n    border-radius: 2'
    'px;\n    transition: width 0.3s ease;\n}\n\n.spec-bar-fill.green { background: var'
    '(--green); }\n.spec-bar-fill.blue { background: var(--text); }\n.spec-bar-fill.y'
    'ellow { background: var(--yellow); }\n.spec-bar-fill.red { background: var(--re'
    'd); }\n\n/* ===== THEME TOGGLE ===== */\n.theme-toggle {\n    background: none;\n  '
    '  border: 1px solid var(--border);\n    border-radius: 6px;\n    width: 32px;\n  '
    '  height: 32px;\n    display: inline-flex;\n    align-items: center;\n    justify'
    '-content: center;\n    cursor: pointer;\n    color: var(--text-muted);\n    trans'
    'ition: all 0.15s ease;\n    flex-shrink: 0;\n    padding: 0;\n}\n\n.theme-toggle:ho'
    'ver { background: var(--bg-hover); color: var(--text); border-color: var(--bor'
    'der-focus); }\n.theme-toggle svg { display: block; }\n\n/* ===== LIGHT THEME ===='
    '= */\nbody.light {\n    --bg: #ffffff;\n    --bg-elevated: #f9fafb;\n    --bg-card'
    ': #ffffff;\n    --bg-hover: #f3f4f6;\n    --bg-input: #f9fafb;\n    --border: #e5'
    'e7eb;\n    --border-focus: #d1d5db;\n    --text: #111827;\n    --text-muted: #4b5'
    '563;\n    --text-dim: #9ca3af;\n    --accent: #18181b;\n    --accent-hover: #2727'
    '2a;\n    --accent-glow: rgba(24, 24, 27, 0.1);\n    --green: #16a34a;\n    --gree'
    'n-bg: rgba(22, 163, 74, 0.08);\n    --red: #dc2626;\n    --red-bg: rgba(220, 38,'
    ' 38, 0.06);\n    --yellow: #ca8a04;\n    --yellow-bg: rgba(202, 138, 4, 0.08);\n '
    '   --orange: #ea580c;\n    --orange-bg: rgba(234, 88, 12, 0.08);\n}\n\nbody.light '
    '.sidebar { background: #1c1c21; border-right-color: #27272a; }\nbody.light .sid'
    'ebar-link { color: #a1a1aa; }\nbody.light .sidebar-link:hover { color: #fafafa;'
    ' background: #27272a; }\nbody.light .sidebar-link.active { color: #09090b; back'
    'ground: #ffffff; }\nbody.light .sidebar-link.active svg { color: #09090b; }\nbod'
    'y.light .sidebar-link svg { color: #71717a; }\nbody.light .sidebar-section-labe'
    'l { color: #71717a; }\nbody.light .sidebar-logo { color: #fafafa; }\nbody.light '
    '.topbar { background: rgba(255,255,255,0.85); }\nbody.light .page-bg { opacity:'
    ' 0.06; }\nbody.light .spec-bar-track { background: #f3f4f6; }\nbody.light .statu'
    's-running .status-dot { box-shadow: 0 0 6px var(--green); }\n\n/* ===== HAMBURGE'
    'R ===== */\n.hamburger {\n    display: none;\n    background: none;\n    border: n'
    'one;\n    color: var(--text-muted);\n    cursor: pointer;\n    padding: 4px;\n    '
    'border-radius: 6px;\n    align-items: center;\n    justify-content: center;\n}\n.h'
    'amburger:hover { background: var(--bg-hover); color: var(--text); }\n\n/* ===== '
    'SIDEBAR OVERLAY ===== */\n.sidebar-overlay {\n    display: none;\n    position: f'
    'ixed;\n    inset: 0;\n    background: rgba(0,0,0,0.5);\n    z-index: 45;\n}\n.sideb'
    'ar-overlay.active { display: block; }\n\n/* ===== TOPBAR LEFT ===== */\n.topbar-l'
    'eft {\n    display: flex;\n    align-items: center;\n    gap: 10px;\n}\n\n/* ===== R'
    'ESPONSIVE ===== */\n@media (max-width: 1024px) {\n    .stat-cards { grid-templat'
    'e-columns: repeat(2, 1fr); }\n}\n\n@media (max-width: 768px) {\n    .sidebar {\n   '
    '     transform: translateX(-100%);\n        transition: transform 0.2s ease;\n  '
    '  }\n    .sidebar.open {\n        transform: translateX(0);\n    }\n    .main-cont'
    'ent { margin-left: 0; }\n    .page-bg { left: 0; }\n    .stat-cards { grid-templ'
    'ate-columns: 1fr; }\n    .form-row { grid-template-columns: 1fr; }\n    .topbar-'
    'user-info { display: none; }\n    .topbar-left { display: flex; align-items: ce'
    'nter; gap: 10px; }\n    .hamburger { display: flex !important; }\n    .vps-grid '
    '{ grid-template-columns: 1fr; }\n    .page { padding: 16px; }\n    .page-header '
    '{ flex-direction: column; gap: 12px; }\n    .topbar { padding: 0 12px; }\n    .i'
    'nfo-item { flex-direction: column; align-items: flex-start; gap: 4px; }\n    .d'
    'etail-grid { grid-template-columns: 1fr !important; }\n}\n\n/* ===== SCROLLBAR =='
    '=== */\n::-webkit-scrollbar { width: 6px; height: 6px; }\n::-webkit-scrollbar-tr'
    'ack { background: transparent; }\n::-webkit-scrollbar-thumb { background: var(-'
    '-border); border-radius: 3px; }\n::-webkit-scrollbar-thumb:hover { background: '
    'var(--border-focus); }\n\n/* ===== ANIMATION ===== */\n.fade-in { animation: fade'
    'In 0.2s ease; }\n@keyframes fadeIn { from { opacity: 0; transform: translateY(8'
    'px); } to { opacity: 1; transform: translateY(0); } }\n\n/* ===== MISC ===== */\n'
    ".mono { font-family: 'JetBrains Mono', monospace; }\n.text-dim { color: var(--t"
    'ext-dim); }\n.text-muted { color: var(--text-muted); }\n.text-green { color: var'
    '(--green); }\n.text-red { color: var(--red); }\n.mb-2 { margin-bottom: 8px; }\n.m'
    'b-3 { margin-bottom: 12px; }\n.mb-4 { margin-bottom: 16px; }\n.mt-3 { margin-top'
    ': 12px; }\n\n/* ===== WELCOME BANNER ===== */\n.welcome-banner {\n    background: '
    'linear-gradient(135deg, var(--bg-card), var(--bg-elevated));\n    border: 1px s'
    'olid var(--border);\n    border-radius: var(--radius-lg);\n    padding: 24px 28p'
    'x;\n    display: flex;\n    align-items: center;\n    justify-content: space-betw'
    'een;\n    margin-bottom: 20px;\n}\n\n.welcome-banner h1 {\n    font-size: 22px;\n   '
    ' font-weight: 700;\n    letter-spacing: -0.5px;\n    margin-bottom: 4px;\n}\n\n.wel'
    'come-banner p {\n    font-size: 13px;\n    color: var(--text-dim);\n}\n\n/* ===== S'
    'TAT SUB ===== */\n.stat-sub {\n    font-size: 11px;\n    color: var(--text-dim);\n'
    '    margin-top: 2px;\n}\n\n/* ===== RESOURCE BARS ===== */\n.resource-bars {\n    d'
    'isplay: flex;\n    flex-direction: column;\n    gap: 14px;\n}\n\n.resource-bar-item'
    ' {\n    display: flex;\n    flex-direction: column;\n    gap: 6px;\n}\n\n.resource-b'
    'ar-header {\n    display: flex;\n    justify-content: space-between;\n    font-si'
    'ze: 12px;\n    color: var(--text-muted);\n    font-weight: 500;\n}\n\n.resource-bar'
    '-track {\n    height: 6px;\n    background: var(--bg);\n    border-radius: 3px;\n '
    '   overflow: hidden;\n}\n\n.resource-bar-fill {\n    height: 100%;\n    border-radi'
    'us: 3px;\n    transition: width 0.5s ease;\n}\n\n.resource-bar-fill.green { backgr'
    'ound: var(--green); }\n.resource-bar-fill.blue { background: var(--text); }\n.re'
    'source-bar-fill.yellow { background: var(--yellow); }\n.resource-bar-fill.red {'
    ' background: var(--red); }\n\n/* ===== CHART LEGEND ===== */\n.chart-legend {\n   '
    ' display: flex;\n    gap: 16px;\n    justify-content: center;\n    margin-top: 16'
    'px;\n    font-size: 12px;\n    color: var(--text-dim);\n}\n\n.chart-legend .dot {\n '
    '   display: inline-block;\n    width: 8px;\n    height: 8px;\n    border-radius: '
    '50%;\n    margin-right: 4px;\n    vertical-align: middle;\n}\n\n.chart-legend .dot.'
    'green { background: var(--green); }\n.chart-legend .dot.gray { background: var('
    '--text-dim); }\n.chart-legend .dot.red { background: var(--red); }\n\n/* ===== PR'
    'OFILE AVATAR ===== */\n.profile-avatar-lg {\n    width: 80px;\n    height: 80px;\n'
    '    border-radius: 50%;\n    background: var(--accent);\n    display: flex;\n    '
    'align-items: center;\n    justify-content: center;\n    font-size: 28px;\n    fon'
    't-weight: 700;\n    color: #09090b;\n    margin: 0 auto;\n}\n\n/* ===== LOG OUTPUT '
    '===== */\n.log-output {\n    background: var(--bg);\n    border: 1px solid var(--'
    'border);\n    border-radius: var(--radius);\n    padding: 12px;\n    max-height: '
    "400px;\n    overflow-y: auto;\n    font-family: 'JetBrains Mono', monospace;\n   "
    ' font-size: 11px;\n    margin-top: 12px;\n}\n\n.log-line {\n    display: flex;\n    '
    'gap: 10px;\n    padding: 3px 0;\n    border-bottom: 1px solid rgba(255,255,255,0'
    '.03);\n    line-height: 1.6;\n}\n\n.log-line:hover {\n    background: rgba(255,255,'
    '255,0.02);\n}\n\n.log-time {\n    color: var(--text-dim);\n    white-space: nowrap;'
    '\n}\n\n.log-level {\n    font-weight: 600;\n    white-space: nowrap;\n    min-width:'
    ' 50px;\n}\n\n.log-level.level-info { color: var(--text); }\n.log-level.level-warni'
    'ng { color: var(--yellow); }\n.log-level.level-error { color: var(--red); }\n\n.l'
    'og-source {\n    color: var(--text-dim);\n}\n\n.log-message {\n    color: var(--tex'
    't-muted);\n    word-break: break-word;\n}\n\n/* ===== VPS CARD GRID ===== */\n.vps-'
    'card {\n    background: var(--bg-card);\n    border: 1px solid var(--border);\n  '
    '  border-radius: var(--radius-lg);\n    padding: 16px;\n    transition: border-c'
    'olor 0.15s;\n}\n\n.vps-card:hover {\n    border-color: var(--border-focus);\n}\n\n.vp'
    's-card-header {\n    display: flex;\n    align-items: center;\n    justify-conten'
    't: space-between;\n    margin-bottom: 12px;\n}\n\n.vps-name {\n    font-size: 14px;'
    "\n    font-weight: 600;\n    font-family: 'JetBrains Mono', monospace;\n}\n\n.vps-s"
    'pecs {\n    display: flex;\n    gap: 12px;\n    margin-bottom: 12px;\n}\n\n.vps-spec'
    ' {\n    display: flex;\n    flex-direction: column;\n    gap: 2px;\n}\n\n.vps-spec-l'
    'abel {\n    font-size: 10px;\n    color: var(--text-dim);\n    text-transform: up'
    'percase;\n    letter-spacing: 0.5px;\n}\n\n.vps-spec-value {\n    font-size: 13px;\n'
    '    color: var(--text-muted);\n    font-weight: 500;\n}\n\n.vps-grid {\n    display'
    ': grid;\n    grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));\n    '
    'gap: 12px;\n}\n\n.ssh-box {\n    background: var(--bg);\n    border: 1px solid var('
    '--border);\n    border-radius: var(--radius);\n    padding: 8px 12px;\n    margin'
    "-bottom: 8px;\n    font-family: 'JetBrains Mono', monospace;\n    font-size: 11p"
    'x;\n    color: var(--text-muted);\n    overflow-x: auto;\n    white-space: nowrap'
    ';\n}\n\n.ssh-box code {\n    color: inherit;\n}\n\n.vps-actions {\n    display: flex;\n'
    '    gap: 8px;\n}\n\n/* ===== ADVANCED PAGE STYLES ===== */\n.page-advanced {\n    p'
    "osition: relative;\n}\n\n.page-advanced::before {\n    content: '';\n    position: "
    'fixed;\n    top: 0; left: var(--sidebar-w); right: 0; bottom: 0;\n    background'
    ': radial-gradient(ellipse 60% 40% at 50% 0%, rgba(255,255,255,.03) 0%, transpa'
    'rent 60%);\n    pointer-events: none;\n    z-index: 0;\n}\n\n.page-advanced > * { p'
    'osition: relative; z-index: 1; }\n\n/* Gradient border cards */\n.card-glow {\n   '
    ' position: relative;\n    background: var(--bg-card);\n    border: 1px solid var'
    '(--border);\n    border-radius: var(--radius-lg);\n    padding: 20px;\n    overfl'
    "ow: hidden;\n}\n\n.card-glow::before {\n    content: '';\n    position: absolute;\n "
    '   top: -1px; left: 0; right: 0; height: 2px;\n    background: linear-gradient('
    '90deg, transparent, rgba(255,255,255,.15), transparent);\n    opacity: 0;\n    t'
    'ransition: opacity .3s;\n}\n\n.card-glow:hover::before { opacity: 1; }\n\n/* Stat c'
    'ard glow */\n.stat-card {\n    transition: all .2s ease;\n}\n\n.stat-card:hover {\n '
    '   border-color: rgba(255,255,255,.1);\n    transform: translateY(-1px);\n}\n\n/* '
    'Welcome banner advanced */\n.welcome-banner {\n    position: relative;\n    overf'
    "low: hidden;\n}\n\n.welcome-banner::before {\n    content: '';\n    position: absol"
    'ute;\n    top: -50%; right: -20%;\n    width: 300px; height: 300px;\n    backgrou'
    'nd: radial-gradient(circle, rgba(255,255,255,.03) 0%, transparent 70%);\n    po'
    'inter-events: none;\n}\n\n/* VPS card hover */\n.vps-card {\n    transition: all .2'
    's ease;\n}\n\n.vps-card:hover {\n    border-color: rgba(255,255,255,.1);\n    trans'
    'form: translateY(-2px);\n    box-shadow: 0 4px 20px rgba(0,0,0,.2);\n}\n\n/* Table'
    ' row hover */\ntr:hover td {\n    background: rgba(255,255,255,.03);\n}\n\n/* Butto'
    'n transitions */\n.btn {\n    transition: all .15s ease;\n}\n\n.btn:active {\n    tr'
    'ansform: scale(.98);\n}\n\n/* Smooth scrolling */\n.page {\n    scroll-behavior: sm'
    'ooth;\n}\n\n/* Card title with gradient underline */\n.card-title-gradient {\n    f'
    'ont-size: 14px;\n    font-weight: 600;\n    display: flex;\n    align-items: cent'
    'er;\n    gap: 8px;\n    padding-bottom: 12px;\n    margin-bottom: 16px;\n    borde'
    'r-bottom: 1px solid var(--border);\n    background: linear-gradient(90deg, var('
    '--text), var(--text-dim));\n    -webkit-background-clip: text;\n    -webkit-text'
    '-fill-color: transparent;\n}\n\n/* Detail grid */\n.detail-grid {\n    display: gri'
    'd;\n    grid-template-columns: 1fr 320px;\n    gap: 16px;\n    align-items: start'
    ';\n}\n\n@media (max-width: 768px) {\n    .detail-grid { grid-template-columns: 1fr'
    ' !important; }\n}\n'
)
EMBEDDED_JS = (
    "function getTheme() {\n    return localStorage.getItem('theme') || 'dark';\n}\n\nf"
    "unction setTheme(theme) {\n    localStorage.setItem('theme', theme);\n    docume"
    "nt.body.className = theme === 'light' ? 'light' : '';\n    updateThemeIcon();\n}"
    "\n\nfunction toggleTheme() {\n    setTheme(getTheme() === 'dark' ? 'light' : 'dar"
    "k');\n}\n\nfunction updateThemeIcon() {\n    const btn = document.querySelector('."
    "theme-toggle');\n    if (!btn) return;\n    const isDark = getTheme() === 'dark'"
    ';\n    btn.innerHTML = isDark\n        ? \'<svg width="16" height="16"><use href='
    '"#icon-sun"/></svg>\'\n        : \'<svg width="16" height="16"><use href="#icon-m'
    'oon"/></svg>\';\n}\n\nfunction copyToClipboard(text) {\n    if (navigator.clipboard'
    ' && navigator.clipboard.writeText) {\n        navigator.clipboard.writeText(tex'
    "t).then(function() {\n            showToast('Copied to clipboard');\n        })."
    'catch(function() {\n            fallbackCopy(text);\n        });\n    } else {\n  '
    '      fallbackCopy(text);\n    }\n}\nfunction fallbackCopy(text) {\n    var el = d'
    "ocument.createElement('textarea');\n    el.value = text;\n    document.body.appe"
    "ndChild(el);\n    el.select();\n    document.execCommand('copy');\n    document.b"
    "ody.removeChild(el);\n    showToast('Copied to clipboard');\n}\n\nfunction showToa"
    "st(msg) {\n    const t = document.createElement('div');\n    t.textContent = msg"
    ";\n    const isLight = getTheme() === 'light';\n    Object.assign(t.style, {\n   "
    "     position: 'fixed',\n        bottom: '20px',\n        right: '20px',\n       "
    " background: isLight ? '#ffffff' : '#18181b',\n        color: isLight ? '#11182"
    "7' : '#fafafa',\n        border: `1px solid ${isLight ? '#e5e7eb' : '#27272a'}`"
    ",\n        padding: '8px 14px',\n        borderRadius: '8px',\n        fontSize: "
    "'13px',\n        fontFamily: 'Inter, sans-serif',\n        zIndex: '9999',\n     "
    "   boxShadow: isLight ? '0 4px 12px rgba(0,0,0,0.1)' : '0 4px 12px rgba(0,0,0,"
    "0.4)',\n        animation: 'fadeIn 0.2s ease'\n    });\n    document.body.appendC"
    "hild(t);\n    setTimeout(() => {\n        t.style.opacity = '0';\n        t.style"
    ".transition = 'opacity 0.2s';\n        setTimeout(() => t.remove(), 200);\n    }"
    ', 2000);\n}\n\nfunction openModal(id) {\n    document.getElementById(id).classList'
    ".add('active');\n}\n\nfunction closeModal(id) {\n    document.getElementById(id).c"
    "lassList.remove('active');\n}\n\nfunction confirmAction(msg, cb) {\n    if (confir"
    "m(msg)) cb();\n}\n\ndocument.addEventListener('DOMContentLoaded', () => {\n    set"
    "Theme(getTheme());\n\n    document.querySelectorAll('.modal-bg').forEach(m => {\n"
    "        m.addEventListener('click', e => {\n            if (e.target === m) m.c"
    "lassList.remove('active');\n        });\n    });\n\n    document.querySelectorAll("
    "'.alert').forEach(a => {\n        setTimeout(() => {\n            a.style.opacit"
    "y = '0';\n            a.style.transition = 'opacity 0.3s';\n            setTimeo"
    'ut(() => a.remove(), 300);\n        }, 4000);\n    });\n\n    document.querySelect'
    "orAll('form').forEach(f => {\n        f.addEventListener('submit', function() {"
    '\n            const b = this.querySelector(\'button[type="submit"]\');\n          '
    '  if (b && !b.dataset.noDisable) {\n                b.disabled = true;\n        '
    "        b.style.opacity = '0.6';\n            }\n        });\n    });\n});\n\nfuncti"
    'on populateEditModal(id, name, hostname, nodeUrl, apiKey, maxVps, isLocal) {\n '
    "   document.getElementById('editNodeId').value = id;\n    document.getElementBy"
    "Id('editNodeName').value = name;\n    document.getElementById('editNodeHostname"
    "').value = hostname;\n    document.getElementById('editNodeUrl').value = nodeUr"
    "l;\n    document.getElementById('editNodeApiKey').value = apiKey;\n    document."
    "getElementById('editNodeMaxVps').value = maxVps;\n    var extraFields = documen"
    "t.getElementById('editNodeExtraFields');\n    if (extraFields) { extraFields.st"
    "yle.display = isLocal ? 'none' : ''; }\n    openModal('editNodeModal');\n}\n"
)
from jinja2 import DictLoader
DATABASE = 'database.db'
SERVER_LIMIT = 5
import time as _time

def _lxd_request(method, path, data, timeout):

    class _UnixConn(http.client.HTTPConnection):
    
        def __init__(self = None):
            super().__init__('localhost')

    
        def connect(self):
            self.sock = _socket.socket(_socket.AF_UNIX, _socket.SOCK_STREAM)
            self.sock.connect('/var/snap/lxd/common/lxd/unix.socket')

        __classcell__ = None

    conn = _UnixConn()
    body = json.dumps(data).encode() if data else None
    headers = {
        'Content-Type': 'application/json' } if body else { }
    # WARNING: Decompyle incomplete

def _lxc_fix_networking(name):

    try:
        import subprocess as _sp
        _sp.run([
            'lxc',
            'exec',
            name,
            '--',
            'sh',
            '-c',
            'cat > /opt/udhcpc.sh << \'SCRIPT\'\n#!/bin/sh\ncase "$1" in\n  bound|renew)\n    ip addr add $ip/$subnet dev $interface 2>/dev/null\n    [ -n "$router" ] && ip route add default via $router dev $interface 2>/dev/null\n    if [ -n "$dns" ]; then\n      > /etc/resolv.conf\n      for ns in $dns; do\n        echo "nameserver $ns" >> /etc/resolv.conf\n      done\n    fi\n    ;;\n  deconfig)\n    ip addr flush dev $interface 2>/dev/null\n    ;;\nesac\nSCRIPT\nchmod 755 /opt/udhcpc.sh'], 30, True, **('timeout', 'capture_output'))
        for _ in range(15):
            r = _sp.run([
                'lxc',
                'exec',
                name,
                '--',
                'ip',
                'addr',
                'show',
                'eth0'], True, 10, **('capture_output', 'timeout'))
            if b'inet ' in r.stdout:
                pass
            else:
                _sp.run([
                    'lxc',
                    'exec',
                    name,
                    '--',
                    'busybox',
                    'udhcpc',
                    '-i',
                    'eth0',
                    '-n',
                    '-s',
                    '/opt/udhcpc.sh'], 15, True, **('timeout', 'capture_output'))
                time.sleep(2)
            _sp.run([
                'lxc',
                'exec',
                name,
                '--',
                'sh',
                '-c',
                "grep -q 'nameserver' /etc/resolv.conf 2>/dev/null || echo 'nameserver 10.132.115.1' > /etc/resolv.conf"], 10, True, **('timeout', 'capture_output'))
        return None
        return None

def _parse_ram_to_bytes(ram_str):
    if not ram_str:
        return 0x80000000
    ram_str = None(ram_str).strip().upper()
    if 'GB' in ram_str:
        return int(float(ram_str.replace('GB', '').strip()) * 1073741824)
    if None in ram_str:
        return int(float(ram_str.replace('MB', '').strip()) * 1048576)

def _parse_cpu_count(cpu_str):
    if not cpu_str:
        return 1
    m = None.search('(\\d+)', str(cpu_str))
    if m:
        return int(m.group(1))

def lxc_create(name, os_type, ram, cpu, disk):
    ram_bytes = _parse_ram_to_bytes(ram)
    cpu_count = _parse_cpu_count(cpu)

    try:
        disk_bytes = int(float(str(disk).replace('GB', '').strip()) * 1073741824)
    finally:
        pass
    disk_bytes = 0x500000000
    if os_type.startswith('backup-'):
        source = {
            'type': 'image',
            'alias': os_type }
    else:
        alias = LXC_IMAGE_MAP.get(os_type, LXC_IMAGE_MAP.get('vps-' + os_type, None))
        if not alias:
            alias = '22.04' if ':' not in os_type else os_type
        source = {
            'type': 'image',
            'mode': 'pull',
            'server': 'https://cloud-images.ubuntu.com/releases/',
            'protocol': 'simplestreams',
            'alias': alias }

    config = {
        'source': source,
        'profiles': [
            'default'],
        'name': name,
        'config': {
            'limits.memory': str(ram_bytes),
            'limits.cpu': str(cpu_count) },
        'devices': {
            'root': {
                'type': 'disk',
                'path': '/',
                'pool': 'default',
                'size': str(disk_bytes) } } }
    (code, resp) = _lxd_request('POST', '/1.0/containers?wait=600', config, **('data',))
    if code not in (200, 201, 202):
        if isinstance(resp, dict):
            raise Exception(f'''Failed to create LXC container: {resp.get('error', '')}''')
        raise None(f'''{'Failed to create LXC container: '}''')
    if None in (201, 202) and isinstance(resp, dict) and resp.get('operation'):
        op_url = resp['operation']
        deadline = time.time() + 600
        if time.time() < deadline:
            (o_code, o_resp) = _lxd_request('GET', op_url)
            if o_code == 200 and isinstance(o_resp, dict):
                meta = o_resp.get('metadata', { })
                if meta.get('status') == 'Success':
                    pass
                elif meta.get('status') == 'Failure':
                    raise Exception(f'''LXD create operation failed: {meta}''')
            time.sleep(1)
            if not time.time() < deadline:
                _lxc_fix_networking(name)
                return name

def lxc_start(name):
    _lxd_request('PUT', f'''/1.0/containers/{name}/state?wait=600''', {
        'action': 'start' }, **('data',))
    time.sleep(2)
    _lxc_fix_networking(name)

def lxc_stop(name, timeout):
    (code, resp) = _lxd_request('PUT', f'''/1.0/containers/{name}/state?wait=600''', {
        'action': 'stop',
        'timeout': timeout }, **('data',))
    if code in (201, 202) and isinstance(resp, dict) and resp.get('operation'):
        op_url = resp['operation']
        deadline = time.time() + 600
        if time.time() < deadline:
            (o_code, o_resp) = _lxd_request('GET', op_url)
            if o_code == 200 and isinstance(o_resp, dict):
                meta = o_resp.get('metadata', { })
                if meta.get('status') == 'Success':
                    pass
                elif meta.get('status') == 'Failure':
                    err = str(meta.get('err', ''))
                    if 'already stopped' in err.lower():
                        pass
                    else:
                        raise Exception(f'''LXD stop failed: {meta}''')
                    None.sleep(2)
                    if not time.time() < deadline:
                        time.sleep(1)
                        return None

def lxc_restart(name):
    _lxd_request('PUT', f'''/1.0/containers/{name}/state?wait=600''', {
        'action': 'restart',
        'timeout': 60 }, **('data',))
    time.sleep(3)
    _lxc_fix_networking(name)

def lxc_destroy(name):
    (code, resp) = _lxd_request('DELETE', f'''/1.0/containers/{name}?wait=600''')
    if code in (201, 202) and isinstance(resp, dict) and resp.get('operation'):
        op_url = resp['operation']
        deadline = time.time() + 600
        if time.time() < deadline:
            (o_code, o_resp) = _lxd_request('GET', op_url)
            if o_code == 200 and isinstance(o_resp, dict):
                meta = o_resp.get('metadata', { })
                if meta.get('status') == 'Success':
                    pass
                elif meta.get('status') == 'Failure':
                    raise Exception(f'''LXD destroy failed: {meta}''')
            time.sleep(2)
            if not time.time() < deadline:
                for i in range(30):
                    (c_code, _) = _lxd_request('GET', f'''/1.0/containers/{name}''')
                    if c_code == 404:
                        return None
                    None.sleep(1)
                return None

def lxc_status(name):
    (code, resp) = _lxd_request('GET', f'''/1.0/containers/{name}/state?recursion=1''')
    if code == 200 and isinstance(resp, dict):
        meta = resp.get('metadata', resp)
        return meta.get('status', 'unknown').lower()

def lxc_get_ip(name):
    (code, resp) = _lxd_request('GET', f'''/1.0/containers/{name}/state?recursion=1''')
    if code == 200 and isinstance(resp, dict):
        meta = resp.get('metadata', resp)
        net = meta.get('network', { })
        for iface, data in net.items():
            if iface != 'lo':
                addrs = data.get('addresses', [])
                for a in addrs:
                    if a.get('family') == 'inet':
                        return a.get('address', '')
                    return ''

def _parse_mem_limit(val):
    val = val.strip()
    m = re.match('^(\\d+)([KMGTP]i?B?|B)?$', val, re.IGNORECASE)
    if not m:
        return None
    num = None(m.group(1))
    if not m.group(2):
        pass
    unit = ''.upper()
    # WARNING: Decompyle incomplete

def lxc_get_stats(name):
    (code, resp) = _lxd_request('GET', f'''/1.0/containers/{name}/state?recursion=1''')
    stats = {
        'cpu_percent': 0,
        'memory_used': 0,
        'memory_limit': 0,
        'memory_percent': 0,
        'net_rx': 0,
        'net_tx': 0,
        'pids': 0 }
    if not code != 200 or isinstance(resp, dict):
        return stats
    meta = None.get('metadata', resp)
    mem = meta.get('memory', { })
    stats['memory_used'] = mem.get('usage', 0)
    (c_code, c_resp) = _lxd_request('GET', f'''/1.0/containers/{name}''')
    if c_code == 200 and isinstance(c_resp, dict):
        c_meta = c_resp.get('metadata', c_resp)
        mem_limit = c_meta.get('config', { }).get('limits.memory', '')
        if mem_limit:
            ml = _parse_mem_limit(mem_limit)
            if ml:
                stats['memory_limit'] = ml
    if stats['memory_limit'] == 0:
        stats['memory_limit'] = mem.get('total', 0)
    if stats['memory_limit'] == 0:
        stats['memory_limit'] = mem.get('usage_in_bytes', 0)
    if stats['memory_limit'] > 0:
        stats['memory_percent'] = round((stats['memory_used'] / stats['memory_limit']) * 100, 2)

    try:
        (exit_code, top_out) = lxc_attach(name, 'top -bn1 | head -5', 5, **('timeout',))
        if isinstance(top_out, bytes):
            top_out = top_out.decode('utf-8', 'ignore', **('errors',))
        for line in str(top_out).split('\n'):
            if '%Cpu' in line or '%cpu' in line.lower():
                parts = line.split()
                for i, p in enumerate(parts):
                    if 'us' in p and i > 0:
                    
                        try:
                            stats['cpu_percent'] = round(float(parts[i - 1]), 1)
                        finally:
                            pass
                        continue
                        continue
                        (_, ps_out) = lxc_attach(name, 'ps aux | wc -l', 5, **('timeout',))
                        if isinstance(ps_out, bytes):
                            ps_out = ps_out.decode('utf-8', 'ignore', **('errors',))

    
        try:
            stats['pids'] = int(str(ps_out).strip()) - 1
        finally:
            pass
        net = meta.get('network', { })
        for iface, data in net.items():
            if iface != 'lo':
                stats['net_rx'] += data.get('counters', { }).get('bytes_received', 0)
                stats['net_tx'] += data.get('counters', { }).get('bytes_sent', 0)
        return stats

def lxc_info(name):
    (code, resp) = _lxd_request('GET', f'''/1.0/containers/{name}/state''')
    if code != 200:
        return None
    if None(resp, dict):
        return resp

def lxc_snapshot_create(name, snap_name):
    (code, resp) = _lxd_request('POST', f'''/1.0/containers/{name}/snapshots''', {
        'name': snap_name,
        'stateful': False }, **('data',))
    if code not in (200, 201, 202):
        if isinstance(resp, dict):
            raise Exception(f'''Failed to create snapshot: {resp.get('error', '')}''')
        raise None(f'''{'Failed to create snapshot: '}''')

def lxc_snapshot_list(name):
    (code, resp) = _lxd_request('GET', f'''/1.0/containers/{name}/snapshots''')
    if code == 200 and isinstance(resp, dict):
        return (lambda .0: [ p.split('/')[-1] for p in .0 ])(resp.get('metadata', []))

def lxc_snapshot_restore(name, snap_name):
    _lxd_request('PUT', f'''/1.0/containers/{name}/state''', {
        'action': 'stop' }, **('data',))
    time.sleep(2)
    (code, resp) = _lxd_request('PUT', f'''/1.0/containers/{name}''', {
        'restore': f'''/1.0/containers/{name}/snapshots/{snap_name}''' }, **('data',))
    if code not in (200, 202):
        if isinstance(resp, dict):
            raise Exception(f'''Failed to restore snapshot: {resp.get('error', '')}''')
        raise None(f'''{'Failed to restore snapshot: '}''')

def lxc_snapshot_delete(name, snap_name):
    _lxd_request('DELETE', f'''/1.0/containers/{name}/snapshots/{snap_name}''')

def lxc_get_version():
    (code, resp) = _lxd_request('GET', '/1.0')
    if code == 200 and isinstance(resp, dict):
        return resp.get('metadata', { }).get('environment', { }).get('server_version', 'unknown')

def lxc_is_available():

    try:
        (code, _) = _lxd_request('GET', '/1.0')
    finally:
        return None
        return False

def lxc_copy_file_to_container(name, container_path, file_data):

    class _UC(http.client.HTTPConnection):
    
        def __init__(self = None):
            super().__init__('localhost', 60, **('timeout',))

    
        def connect(self):
            self.sock = _socket.socket(_socket.AF_UNIX, _socket.SOCK_STREAM)
            self.sock.connect('/var/snap/lxd/common/lxd/unix.socket')

        __classcell__ = None

    conn = _UC()
    # WARNING: Decompyle incomplete

def lxc_copy_file_from_container(name, container_path):
    (code, resp) = _lxd_request('GET', f'''/1.0/containers/{name}/files?path={container_path}''')
    if code == 200:
        if isinstance(resp, bytes):
            return resp
        if None(resp, str):
            return resp.encode()
        return None
    raise None(f'''Failed to read file: {resp}''')

def lxc_put_archive(name, path, data):

    class _UC(http.client.HTTPConnection):
    
        def __init__(self = None):
            super().__init__('localhost', 120, **('timeout',))

    
        def connect(self):
            self.sock = _socket.socket(_socket.AF_UNIX, _socket.SOCK_STREAM)
            self.sock.connect('/var/snap/lxd/common/lxd/unix.socket')

        __classcell__ = None

    conn = _UC()
    # WARNING: Decompyle incomplete

def lxc_get_archive(name, path):
    (code, resp) = _lxd_request('GET', f'''/1.0/containers/{name}/files?path={path}''')
    if code == 200:
        if isinstance(resp, bytes):
            return resp
        if None(resp, str):
            return resp.encode()
        return None
    raise None(f'''Failed to get archive: {resp}''')

def lxc_list():
    (code, resp) = _lxd_request('GET', '/1.0/containers')
    if code == 200 and isinstance(resp, dict):
        return (lambda .0: [ p.split('/')[-1] for p in .0 ])(resp.get('metadata', []))

def lxc_list_all():
    (code, resp) = _lxd_request('GET', '/1.0/containers?recursion=1')
    if code == 200 and isinstance(resp, dict):
        return resp.get('metadata', [])

def lxc_attach(name, command, timeout, **kwargs):
    (code, resp) = _lxd_request('POST', f'''/1.0/containers/{name}/exec''', {
        'command': [
            '/bin/sh',
            '-c',
            command],
        'record-output': True,
        'environment': {
            'TERM': 'dumb' } }, timeout, **('data', 'timeout'))
    if code not in (200, 201, 202) or resp.get('type') != 'async':
        return (1, b'')
    op_url = None.get('operation', '')
    if not op_url:
        return (1, b'')
    deadline = None.time() + timeout
    if time.time() < deadline:
        (o_code, o_resp) = _lxd_request('GET', op_url)
        if o_code == 200:
            meta = o_resp.get('metadata', { })
            if meta.get('status') == 'Success':
                output = meta.get('metadata', { }).get('output', { })
                paths_to_check = []
                if isinstance(output, dict):
                    paths_to_check = list(output.values())
                elif isinstance(output, list):
                    paths_to_check = output
                for p in paths_to_check:
                    if isinstance(p, str) and 'stdout' in p:
                    
                        class _UC(http.client.HTTPConnection):
                        
                            def __init__(self = None):
                                super().__init__('localhost', 10, **('timeout',))

                        
                            def connect(self):
                                self.sock = _socket.socket(_socket.AF_UNIX, _socket.SOCK_STREAM)
                                self.sock.connect('/var/snap/lxd/common/lxd/unix.socket')

                            __classcell__ = None

                        c = _UC()
                        c.request('GET', p)
                        r = c.getresponse()
                        return (meta.get('metadata', { }).get('return-code', 0), r.read())
                    return (meta.get('metadata', { }).get('return-code', 0), b'')
                    if meta.get('status') == 'Failure':
                        return (1, b'')
                    None.sleep(0.3)
                    if not time.time() < deadline:
                        return (1, b'')

def strip_ansi(text):
    return re.sub('\\x1b\\[[0-9;]*m', '', text)

@app.route'/static/css/style.css'(...)<code object embedded_css at 0x7f7b786dbc00, file "Py-Fuscate", line 451>'embedded_css'
def embedded_css():
    return Response(EMBEDDED_CSS, 'text/css', **('mimetype',))

@app.route'/static/js/main.js'(...)<code object embedded_js at 0x7f7b786dbcb0, file "Py-Fuscate", line 455>'embedded_js'
def embedded_js():
    return Response(EMBEDDED_JS, 'application/javascript', **('mimetype',))

@app.before_request<code object make_session_permanent at 0x7f7b786dbd60, file "Py-Fuscate", line 471>'make_session_permanent'
def make_session_permanent():
    session.permanent = True

def get_db():
    conn = sqlite3.connect(DATABASE, 10, **('timeout',))
    conn.row_factory = sqlite3.Row
    conn.execute('PRAGMA journal_mode=WAL')
    conn.execute('PRAGMA busy_timeout=10000')
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('\n        CREATE TABLE IF NOT EXISTS users (\n            id INTEGER PRIMARY KEY AUTOINCREMENT,\n            username TEXT UNIQUE NOT NULL,\n            email TEXT UNIQUE NOT NULL,\n            password TEXT NOT NULL,\n            api_key TEXT,\n            is_admin INTEGER DEFAULT 0,\n            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP\n        )\n    ')
    cursor.execute("\n        CREATE TABLE IF NOT EXISTS vps (\n            id INTEGER PRIMARY KEY AUTOINCREMENT,\n            user_id INTEGER NOT NULL,\n            node_id INTEGER DEFAULT NULL,\n            container_id TEXT,\n            container_name TEXT,\n            ssh_command TEXT,\n            status TEXT DEFAULT 'creating',\n            os_type TEXT DEFAULT 'ubuntu-22.04',\n            ram TEXT DEFAULT '2GB',\n            cpu TEXT DEFAULT '1 vCPU',\n            disk TEXT DEFAULT '20GB',\n            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,\n            FOREIGN KEY (user_id) REFERENCES users(id),\n            FOREIGN KEY (node_id) REFERENCES nodes(id)\n        )\n    ")
    cursor.execute("\n        CREATE TABLE IF NOT EXISTS port_forwards (\n            id INTEGER PRIMARY KEY AUTOINCREMENT,\n            user_id INTEGER NOT NULL,\n            vps_id INTEGER NOT NULL,\n            local_port INTEGER NOT NULL,\n            remote_port INTEGER NOT NULL,\n            serveo_url TEXT,\n            status TEXT DEFAULT 'active',\n            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,\n            FOREIGN KEY (user_id) REFERENCES users(id),\n            FOREIGN KEY (vps_id) REFERENCES vps(id)\n        )\n    ")
    cursor.execute('\n        CREATE TABLE IF NOT EXISTS activity_log (\n            id INTEGER PRIMARY KEY AUTOINCREMENT,\n            user_id INTEGER NOT NULL,\n            action TEXT NOT NULL,\n            resource TEXT,\n            details TEXT,\n            ip_address TEXT,\n            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,\n            FOREIGN KEY (user_id) REFERENCES users(id)\n        )\n    ')
    cursor.execute("\n        CREATE TABLE IF NOT EXISTS settings (\n            id INTEGER PRIMARY KEY AUTOINCREMENT,\n            site_name TEXT DEFAULT 'HyperVM',\n            site_description TEXT DEFAULT 'HyperVM — High-Performance VPS Management Panel | Developed by NotFlexxy_1',\n            footer_text TEXT DEFAULT 'Powered by HyperVM · Developed by NotFlexxy_1',\n            timezone TEXT DEFAULT 'UTC',\n            registration_enabled INTEGER DEFAULT 1,\n            logo_url TEXT DEFAULT 'https://i.postimg.cc/VvWF53xk/hypernet-logo.png',\n            favicon_url TEXT DEFAULT 'https://i.postimg.cc/VvWF53xk/hypernet-logo.png',\n            cpu_threshold INTEGER DEFAULT 90,\n            ram_threshold INTEGER DEFAULT 90,\n            max_vps_per_user INTEGER DEFAULT 5,\n            max_ports_per_user INTEGER DEFAULT 20,\n            hostname_prefix TEXT DEFAULT 'vps'\n        )\n    ")

    try:
        cursor.execute("ALTER TABLE settings ADD COLUMN hostname_prefix TEXT DEFAULT 'vps'")
    finally:
        pass
    cursor.execute("\n        CREATE TABLE IF NOT EXISTS nodes (\n            id INTEGER PRIMARY KEY AUTOINCREMENT,\n            name TEXT NOT NULL,\n            hostname TEXT NOT NULL,\n            node_url TEXT DEFAULT '',\n            api_key TEXT DEFAULT '',\n            status TEXT DEFAULT 'online',\n            vps_count INTEGER DEFAULT 0,\n            max_vps INTEGER DEFAULT 500,\n            cpu_usage REAL DEFAULT 0,\n            ram_usage REAL DEFAULT 0,\n            is_local INTEGER DEFAULT 1,\n            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP\n        )\n    ")
    cursor.execute("\n        CREATE TABLE IF NOT EXISTS system_logs (\n            id INTEGER PRIMARY KEY AUTOINCREMENT,\n            level TEXT DEFAULT 'info',\n            message TEXT NOT NULL,\n            source TEXT DEFAULT 'system',\n            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP\n        )\n    ")
    cursor.execute('\n        CREATE TABLE IF NOT EXISTS backups (\n            id INTEGER PRIMARY KEY AUTOINCREMENT,\n            vps_id INTEGER NOT NULL,\n            user_id INTEGER NOT NULL,\n            name TEXT NOT NULL,\n            image_name TEXT NOT NULL,\n            size_mb REAL DEFAULT 0,\n            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,\n            FOREIGN KEY (vps_id) REFERENCES vps(id),\n            FOREIGN KEY (user_id) REFERENCES users(id)\n        )\n    ')
    cursor.execute('\n        CREATE TABLE IF NOT EXISTS vps_shares (\n            id INTEGER PRIMARY KEY AUTOINCREMENT,\n            vps_id INTEGER NOT NULL,\n            shared_with INTEGER NOT NULL,\n            shared_by INTEGER NOT NULL,\n            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,\n            FOREIGN KEY (vps_id) REFERENCES vps(id),\n            FOREIGN KEY (shared_with) REFERENCES users(id),\n            FOREIGN KEY (shared_by) REFERENCES users(id)\n        )\n    ')
    cursor.execute("\n        CREATE TABLE IF NOT EXISTS tickets (\n            id INTEGER PRIMARY KEY AUTOINCREMENT,\n            user_id INTEGER NOT NULL,\n            subject TEXT NOT NULL,\n            status TEXT DEFAULT 'open',\n            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,\n            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,\n            FOREIGN KEY (user_id) REFERENCES users(id)\n        )\n    ")
    cursor.execute('\n        CREATE TABLE IF NOT EXISTS ticket_replies (\n            id INTEGER PRIMARY KEY AUTOINCREMENT,\n            ticket_id INTEGER NOT NULL,\n            user_id INTEGER NOT NULL,\n            message TEXT NOT NULL,\n            is_admin INTEGER DEFAULT 0,\n            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,\n            FOREIGN KEY (ticket_id) REFERENCES tickets(id),\n            FOREIGN KEY (user_id) REFERENCES users(id)\n        )\n    ')
    cursor.execute("\n        CREATE TABLE IF NOT EXISTS vps_schedules (\n            id INTEGER PRIMARY KEY AUTOINCREMENT,\n            vps_id INTEGER NOT NULL,\n            user_id INTEGER NOT NULL,\n            action TEXT NOT NULL,\n            time TEXT NOT NULL,\n            days TEXT DEFAULT 'everyday',\n            enabled INTEGER DEFAULT 1,\n            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,\n            FOREIGN KEY (vps_id) REFERENCES vps(id),\n            FOREIGN KEY (user_id) REFERENCES users(id)\n        )\n    ")
    conn.commit()
    migrations = [
        ("ALTER TABLE settings ADD COLUMN port_forwarding_method TEXT DEFAULT 'serveo'", []),
        ("ALTER TABLE settings ADD COLUMN public_ipv4 TEXT DEFAULT ''", []),
        ("ALTER TABLE port_forwards ADD COLUMN method TEXT DEFAULT 'serveo'", []),
        ('ALTER TABLE port_forwards ADD COLUMN socat_pid INTEGER DEFAULT NULL', []),
        ('ALTER TABLE users ADD COLUMN is_banned INTEGER DEFAULT 0', []),
        ("ALTER TABLE users ADD COLUMN role TEXT DEFAULT 'user'", []),
        ("ALTER TABLE settings ADD COLUMN icon_path TEXT DEFAULT ''", []),
        ('ALTER TABLE settings ADD COLUMN rate_limit_auth INTEGER DEFAULT 10', []),
        ('ALTER TABLE settings ADD COLUMN rate_limit_api INTEGER DEFAULT 60', []),
        ('ALTER TABLE settings ADD COLUMN rate_limit_heavy INTEGER DEFAULT 5', []),
        ('ALTER TABLE vps ADD COLUMN max_backups INTEGER DEFAULT 0', []),
        ('ALTER TABLE vps ADD COLUMN expires_at TIMESTAMP DEFAULT NULL', []),
        ('ALTER TABLE settings ADD COLUMN default_vps_days INTEGER DEFAULT 0', []),
        ('ALTER TABLE vps ADD COLUMN ssh_password TEXT DEFAULT NULL', [])]
    for sql, params in migrations:
    
        try:
            conn.execute(sql, params)
        finally:
            continue
            continue
            conn.commit()
            conn.close()
            return None

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def generate_api_key():
    return 'fwa-' + ''.join(random.choices(string.ascii_lowercase + string.digits, 32, **('k',)))

def log_activity(user_id, action, resource, details, ip_address):
    conn = get_db()
    conn.execute('INSERT INTO activity_log (user_id, action, resource, details, ip_address) VALUES (?, ?, ?, ?, ?)', (user_id, action, resource, details, ip_address))
    conn.commit()
    conn.close()

def add_log(level, message, source):
    conn = get_db()
    conn.execute('INSERT INTO system_logs (level, message, source) VALUES (?, ?, ?)', (level, message, source))
    conn.commit()
    conn.close()

def migrate_nodes():
    conn = get_db()

    try:
        conn.execute('ALTER TABLE nodes ADD COLUMN node_url TEXT DEFAULT ""')
    finally:
        pass

    try:
        conn.execute('ALTER TABLE nodes ADD COLUMN api_key TEXT DEFAULT ""')
    finally:
        pass

    try:
        conn.execute('ALTER TABLE vps ADD COLUMN node_id INTEGER DEFAULT NULL')
    finally:
        pass

    try:
        conn.execute('ALTER TABLE settings ADD COLUMN max_ports_per_user INTEGER DEFAULT 20')
    finally:
        pass

    try:
        conn.execute('ALTER TABLE settings ADD COLUMN icon_path TEXT DEFAULT ""')
    finally:
        pass

    try:
        conn.execute('ALTER TABLE settings ADD COLUMN rate_limit_auth INTEGER DEFAULT 10')
    finally:
        pass

    try:
        conn.execute('ALTER TABLE settings ADD COLUMN rate_limit_api INTEGER DEFAULT 60')
    finally:
        pass

    try:
        conn.execute('ALTER TABLE settings ADD COLUMN rate_limit_heavy INTEGER DEFAULT 5')
    finally:
        pass

    try:
        conn.execute('ALTER TABLE users ADD COLUMN is_banned INTEGER DEFAULT 0')
    finally:
        pass

    try:
        conn.execute("ALTER TABLE users ADD COLUMN role TEXT DEFAULT 'user'")
    finally:
        pass

    try:
        conn.execute("UPDATE users SET role = 'owner' WHERE is_admin = 1 AND id = (SELECT MIN(id) FROM users WHERE is_admin = 1)")
    finally:
        pass
    conn.commit()
    conn.close()
    return None

def call_node_api(node_url, api_key, endpoint, method, data, files, stream):
    import requests as req
    url = f'''{node_url.rstrip('/')}{endpoint}'''
    # WARNING: Decompyle incomplete

def get_node_for_vps(vps_id):
    conn = get_db()
    vps = conn.execute('SELECT * FROM vps WHERE id = ?', (vps_id,)).fetchone()
    if not vps:
        conn.close()
        return (None, None)
    node = conn.execute('SELECT * FROM nodes WHERE id = ?', (vps['node_id'],)).fetchone() if None['node_id'] else None
    if not node:
        node = conn.execute('SELECT * FROM nodes WHERE is_local = 1 LIMIT 1').fetchone()
    conn.close()
    return (vps, node)

def get_settings():
    conn = get_db()
    settings = conn.execute('SELECT * FROM settings LIMIT 1').fetchone()
    if not settings:
        conn.execute('INSERT INTO settings DEFAULT VALUES')
        conn.commit()
        settings = conn.execute('SELECT * FROM settings LIMIT 1').fetchone()
    conn.close()
    return settings

def get_rate_limit(tier):
    settings = get_settings()
    defaults = {
        'auth': '10/minute',
        'api': '60/minute',
        'heavy': '5/minute' }
    col = f'''rate_limit_{tier}'''
    if col in settings.keys():
        val = settings[col]
        if val and int(val) > 0:
            return f'''{val}/minute'''
        return None.get(tier, '60/minute')

def login_required(f):

    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login first', 'error')
            return redirect(url_for('login'))
        conn = None()
        user = conn.execute('SELECT is_banned FROM users WHERE id = ?', (session['user_id'],)).fetchone()
        conn.close()
        if user and user['is_banned']:
            session.clear()
            flash('Your account has been banned', 'error')
            return redirect(url_for('login'))
    # WARNING: Decompyle incomplete

    decorated_function = None(decorated_function)
    return decorated_function

def admin_required(f):

    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please login first', 'error')
            return redirect(url_for('login'))
        conn = None()
        user = conn.execute('SELECT * FROM users WHERE id = ?', (session['user_id'],)).fetchone()
        conn.close()
        if not user or user['is_admin']:
            flash('Admin access required', 'error')
            return redirect(url_for('dashboard'))
    # WARNING: Decompyle incomplete

    decorated_function = None(decorated_function)
    return decorated_function

def get_container_ip(container_id):

    try:
        pass
    finally:
        return None
        return None

def start_socat_local(listen_ip, port, container_ip, container_port):
    import subprocess
    import os
    import signal
    import time
    if not container_port:
        container_port = port
    pidfile = f'''/tmp/socat_{port}.pid'''
    logfile = f'''/tmp/socat_{port}.log'''
    # WARNING: Decompyle incomplete

def stop_socat_local(port, pid):
    import os
    import signal
    # WARNING: Decompyle incomplete

def get_random_free_port():
    import socket
    # WARNING: Decompyle incomplete

def generate_container_name():
    s = get_settings()
    prefix = s['hostname_prefix'] if 'hostname_prefix' in s.keys() else 'vps'
    if not prefix:
        prefix = 'vps'
    return prefix + '-' + ''.join(random.choices(string.ascii_lowercase + string.digits, 8, **('k',)))

@app.route'/'(...)<code object index at 0x7f7b78700c90, file "Py-Fuscate", line 895>'index'
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return None('index.html')

def <lambda>():
    return get_rate_limit('auth')

@limiter.limit<code object <lambda> at 0x7f7b78700d40, file "Py-Fuscate", line 901>'<lambda>'(...)<code object register at 0x7f7b78700df0, file "Py-Fuscate", line 900>'register'
@limiter.limit<code object <lambda> at 0x7f7b78700d40, file "Py-Fuscate", line 901>'<lambda>'(...)<code object register at 0x7f7b78700df0, file "Py-Fuscate", line 900>'register'(...)
def register():
    settings = get_settings()
    if not settings['registration_enabled']:
        flash('Registration is currently disabled', 'error')
        return redirect(url_for('login'))
    # WARNING: Decompyle incomplete

@app.context_processor<code object inject_settings at 0x7f7b78700ea0, file "Py-Fuscate", line 937>'inject_settings'
def inject_settings():
    settings = get_settings()
    icon_path = settings['icon_path'] if 'icon_path' in settings.keys() else ''
    return dict(settings, icon_path, **('settings', 'custom_icon'))

@login_required<code object tickets at 0x7f7b78700f50, file "Py-Fuscate", line 942>'tickets'
@login_required<code object tickets at 0x7f7b78700f50, file "Py-Fuscate", line 942>'tickets'(...)
def tickets():
    conn = get_db()
    if session.get('is_admin'):
        ticket_list = conn.execute('\n            SELECT t.*, u.username FROM tickets t\n            JOIN users u ON t.user_id = u.id\n            ORDER BY t.updated_at DESC\n        ').fetchall()
    else:
        ticket_list = conn.execute('\n            SELECT t.*, u.username FROM tickets t\n            JOIN users u ON t.user_id = u.id\n            WHERE t.user_id = ?\n            ORDER BY t.updated_at DESC\n        ', (session['user_id'],)).fetchall()
    conn.close()
    return render_template('tickets.html', ticket_list, **('tickets',))

@login_required<code object create_ticket at 0x7f7b78701000, file "Py-Fuscate", line 961>'create_ticket'
@login_required<code object create_ticket at 0x7f7b78701000, file "Py-Fuscate", line 961>'create_ticket'(...)
def create_ticket():
    subject = request.form.get('subject', '').strip()
    message = request.form.get('message', '').strip()
    if not subject or message:
        flash('Subject and message required', 'error')
        return redirect(url_for('tickets'))
    conn = None()
    cursor = conn.execute('INSERT INTO tickets (user_id, subject) VALUES (?, ?)', (session['user_id'], subject))
    ticket_id = cursor.lastrowid
    conn.execute('INSERT INTO ticket_replies (ticket_id, user_id, message, is_admin) VALUES (?, ?, ?, 0)', (ticket_id, session['user_id'], message))
    conn.commit()
    conn.close()
    flash('Ticket created', 'success')
    return redirect(url_for('ticket_detail', ticket_id, **('ticket_id',)))

@login_required<code object ticket_detail at 0x7f7b787010b0, file "Py-Fuscate", line 979>'ticket_detail'
@login_required<code object ticket_detail at 0x7f7b787010b0, file "Py-Fuscate", line 979>'ticket_detail'(...)
def ticket_detail(ticket_id):
    conn = get_db()
    ticket = conn.execute('SELECT t.*, u.username FROM tickets t JOIN users u ON t.user_id = u.id WHERE t.id = ?', (ticket_id,)).fetchone()
    if not ticket:
        flash('Ticket not found', 'error')
        conn.close()
        return redirect(url_for('tickets'))
    if not None['user_id'] != session['user_id'] and session.get('is_admin'):
        flash('Ticket not found', 'error')
        conn.close()
        return redirect(url_for('tickets'))
    replies = None.execute('\n        SELECT r.*, u.username FROM ticket_replies r\n        JOIN users u ON r.user_id = u.id\n        WHERE r.ticket_id = ?\n        ORDER BY r.created_at ASC\n    ', (ticket_id,)).fetchall()
    conn.close()
    return render_template('ticket_detail.html', ticket, replies, **('ticket', 'replies'))

@login_required<code object reply_ticket at 0x7f7b78701160, file "Py-Fuscate", line 1001>'reply_ticket'
@login_required<code object reply_ticket at 0x7f7b78701160, file "Py-Fuscate", line 1001>'reply_ticket'(...)
def reply_ticket(ticket_id):
    message = request.form.get('message', '').strip()
    if not message:
        flash('Message required', 'error')
        return redirect(url_for('ticket_detail', ticket_id, **('ticket_id',)))
    conn = None()
    ticket = conn.execute('SELECT * FROM tickets WHERE id = ?', (ticket_id,)).fetchone()
    if not ticket:
        flash('Ticket not found', 'error')
        conn.close()
        return redirect(url_for('tickets'))
    if not None['user_id'] != session['user_id'] and session.get('is_admin'):
        flash('Ticket not found', 'error')
        conn.close()
        return redirect(url_for('tickets'))
    is_admin = 1 if None.get('is_admin') else 0
    conn.execute('INSERT INTO ticket_replies (ticket_id, user_id, message, is_admin) VALUES (?, ?, ?, ?)', (ticket_id, session['user_id'], message, is_admin))
    conn.execute('UPDATE tickets SET updated_at = CURRENT_TIMESTAMP WHERE id = ?', (ticket_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('ticket_detail', ticket_id, **('ticket_id',)))

@login_required<code object close_ticket at 0x7f7b78701210, file "Py-Fuscate", line 1025>'close_ticket'
@login_required<code object close_ticket at 0x7f7b78701210, file "Py-Fuscate", line 1025>'close_ticket'(...)
def close_ticket(ticket_id):
    conn = get_db()
    ticket = conn.execute('SELECT * FROM tickets WHERE id = ?', (ticket_id,)).fetchone()
    if not ticket:
        flash('Ticket not found', 'error')
        conn.close()
        return redirect(url_for('tickets'))
    if not None['user_id'] != session['user_id'] and session.get('is_admin'):
        flash('Ticket not found', 'error')
        conn.close()
        return redirect(url_for('tickets'))
    None.execute("UPDATE tickets SET status = 'closed' WHERE id = ?", (ticket_id,))
    conn.commit()
    conn.close()
    flash('Ticket closed', 'success')
    return redirect(url_for('ticket_detail', ticket_id, **('ticket_id',)))

@login_required<code object reopen_ticket at 0x7f7b787012c0, file "Py-Fuscate", line 1043>'reopen_ticket'
@login_required<code object reopen_ticket at 0x7f7b787012c0, file "Py-Fuscate", line 1043>'reopen_ticket'(...)
def reopen_ticket(ticket_id):
    conn = get_db()
    ticket = conn.execute('SELECT * FROM tickets WHERE id = ?', (ticket_id,)).fetchone()
    if not ticket:
        flash('Ticket not found', 'error')
        conn.close()
        return redirect(url_for('tickets'))
    if not None['user_id'] != session['user_id'] and session.get('is_admin'):
        flash('Ticket not found', 'error')
        conn.close()
        return redirect(url_for('tickets'))
    None.execute("UPDATE tickets SET status = 'open' WHERE id = ?", (ticket_id,))
    conn.commit()
    conn.close()
    flash('Ticket reopened', 'success')
    return redirect(url_for('ticket_detail', ticket_id, **('ticket_id',)))

@login_required<code object delete_ticket at 0x7f7b78701370, file "Py-Fuscate", line 1061>'delete_ticket'
@login_required<code object delete_ticket at 0x7f7b78701370, file "Py-Fuscate", line 1061>'delete_ticket'(...)
def delete_ticket(ticket_id):
    conn = get_db()
    ticket = conn.execute('SELECT * FROM tickets WHERE id = ?', (ticket_id,)).fetchone()
    if not ticket:
        flash('Ticket not found', 'error')
        conn.close()
        return redirect(url_for('tickets'))
    if not None['user_id'] != session['user_id'] and session.get('is_admin'):
        flash('Ticket not found', 'error')
        conn.close()
        return redirect(url_for('tickets'))
    None.execute('DELETE FROM ticket_replies WHERE ticket_id = ?', (ticket_id,))
    conn.execute('DELETE FROM tickets WHERE id = ?', (ticket_id,))
    conn.commit()
    conn.close()
    flash('Ticket deleted', 'success')
    return redirect(url_for('tickets'))

def <lambda>():
    return get_rate_limit('auth')

@limiter.limit<code object <lambda> at 0x7f7b78701420, file "Py-Fuscate", line 1081>'<lambda>'(...)<code object login at 0x7f7b787014d0, file "Py-Fuscate", line 1080>'login'
@limiter.limit<code object <lambda> at 0x7f7b78701420, file "Py-Fuscate", line 1081>'<lambda>'(...)<code object login at 0x7f7b787014d0, file "Py-Fuscate", line 1080>'login'(...)
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        conn = get_db()
        user = conn.execute('SELECT * FROM users WHERE username = ? AND password = ?', (username, hash_password(password))).fetchone()
        conn.close()
        if user:
            if user['is_banned']:
                flash('Your account has been banned', 'error')
                return redirect(url_for('login'))
            session['user_id'] = None['id']
            session['username'] = user['username']
            session['is_admin'] = user['is_admin']
            log_activity(user['id'], 'login', 'auth', json.dumps({
                'ip': request.remote_addr }), request.remote_addr)
            add_log('info', f'''User logged in: {username}''', 'auth')
            flash('Login successful!', 'success')
            if user['is_admin']:
                return redirect(url_for('admin_panel'))
            return None(url_for('dashboard'))
        None('Invalid username or password', 'error')
    return render_template('login.html')

@app.route'/logout'(...)<code object logout at 0x7f7b78701580, file "Py-Fuscate", line 1106>'logout'
def logout():
    if 'user_id' in session:
        log_activity(session['user_id'], 'logout', 'auth', None, request.remote_addr)
    session.clear()
    flash('Logged out successfully', 'success')
    return redirect(url_for('index'))

@login_required<code object dashboard at 0x7f7b787016e0, file "Py-Fuscate", line 1113>'dashboard'
@login_required<code object dashboard at 0x7f7b787016e0, file "Py-Fuscate", line 1113>'dashboard'(...)
def dashboard():
    conn = get_db()
    user_vps = conn.execute('SELECT *, NULL as shared_by FROM vps WHERE user_id = ?', (session['user_id'],)).fetchall()
    shared_vps = conn.execute('\n        SELECT v.*, u.username as shared_by\n        FROM vps v\n        JOIN vps_shares s ON v.id = s.vps_id\n        JOIN users u ON s.shared_by = u.id\n        WHERE s.shared_with = ?\n    ', (session['user_id'],)).fetchall()
    vps_list = list(user_vps) + list(shared_vps)
    settings = get_settings()
    total_cpu = 0
    total_ram = 0
    total_storage = 0
    for vps in vps_list:
        cpu_str = vps['cpu'].replace(' vCPU', '').replace(' core', '')
        total_cpu += int(cpu_str) if cpu_str.isdigit() else 1
        ram_str = vps['ram'].replace('GB', '')
        total_ram += int(ram_str) if ram_str.isdigit() else 2
        disk_str = vps['disk'].replace('GB', '')
        total_storage += int(disk_str) if disk_str.isdigit() else 20
    conn.close()
    return render_template('dashboard.html', vps_list, settings, total_cpu, total_ram, total_storage, **('vps_list', 'settings', 'total_cpu', 'total_ram', 'total_storage'))

@login_required<code object profile at 0x7f7b78701840, file "Py-Fuscate", line 1140>'profile'
@login_required<code object profile at 0x7f7b78701840, file "Py-Fuscate", line 1140>'profile'(...)
def profile():
    conn = get_db()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (session['user_id'],)).fetchone()
    activity = conn.execute('SELECT * FROM activity_log WHERE user_id = ? ORDER BY created_at DESC LIMIT 10', (session['user_id'],)).fetchall()
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        current_password = request.form.get('current_password')
        new_password = request.form.get('new_password')
        confirm_password = request.form.get('confirm_password')
        if hash_password(current_password) != user['password']:
            flash('Current password is incorrect', 'error')
        elif new_password and new_password != confirm_password:
            flash('New passwords do not match', 'error')
        elif new_password and len(new_password) < 6:
            flash('Password must be at least 6 characters', 'error')
        elif new_password:
            conn.execute('UPDATE users SET username = ?, email = ?, password = ? WHERE id = ?', (username, email, hash_password(new_password), session['user_id']))
        else:
            conn.execute('UPDATE users SET username = ?, email = ? WHERE id = ?', (username, email, session['user_id']))
        conn.commit()
        session['username'] = username
        log_activity(session['user_id'], 'update_profile', 'settings', None, request.remote_addr)
        flash('Profile updated successfully', 'success')
    conn.close()
    return render_template('profile.html', user, activity, **('user', 'activity'))

@admin_required<code object regen_api_key at 0x7f7b787018f0, file "Py-Fuscate", line 1172>'regen_api_key'
@admin_required<code object regen_api_key at 0x7f7b787018f0, file "Py-Fuscate", line 1172>'regen_api_key'(...)
def regen_api_key():
    conn = get_db()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (session['user_id'],)).fetchone()
    if not user['is_admin']:
        flash('Only admins can manage API keys', 'error')
        conn.close()
        return redirect(url_for('profile'))
    new_key = None()
    conn.execute('UPDATE users SET api_key = ? WHERE id = ?', (new_key, session['user_id']))
    conn.commit()
    conn.close()
    log_activity(session['user_id'], 'regen_api_key', 'security', None, request.remote_addr)
    flash('API key regenerated', 'success')
    return redirect(url_for('profile'))

@login_required<code object vps_detail at 0x7f7b78701b00, file "Py-Fuscate", line 1188>'vps_detail'
@login_required<code object vps_detail at 0x7f7b78701b00, file "Py-Fuscate", line 1188>'vps_detail'(...)
def vps_detail(vps_id):
    (vps, node) = get_node_for_vps(vps_id)
    if not vps:
        flash('VPS not found', 'error')
        return redirect(url_for('dashboard'))
    conn = None()
    is_owner = vps['user_id'] == session['user_id']
    is_shared = conn.execute('SELECT * FROM vps_shares WHERE vps_id = ? AND shared_with = ?', (vps_id, session['user_id'])).fetchone()
    if not is_owner and is_shared and session.get('is_admin'):
        flash('VPS not found', 'error')
        conn.close()
        return redirect(url_for('dashboard'))
    snapshots = None(vps['container_id'] if vps['container_id'] else None, node)
    shares = conn.execute('\n        SELECT s.*, u.username FROM vps_shares s\n        JOIN users u ON s.shared_with = u.id\n        WHERE s.vps_id = ?\n    ', (vps_id,)).fetchall()
    shared_by = None
    if not is_owner:
        row = conn.execute('SELECT s.*, u.username FROM vps_shares s JOIN users u ON s.shared_by = u.id WHERE s.vps_id = ? AND s.shared_with = ?', (vps_id, session['user_id'])).fetchone()
        if row:
            shared_by = row['username']
    conn.close()
    container_status = 'unknown'
    if vps['container_id']:
        if not node and node['is_local']:
            (resp, code) = call_node_api(node['node_url'], node['api_key'], f'''/api/container/{vps['container_id']}/status''')
            if code == 200:
                container_status = resp.get('state', 'unknown')
            else:
                container_status = 'not_found'
        else:
        
            try:
                container_status = lxc_status(vps['container_id'])
            finally:
                pass
            container_status = 'not_found'
            return render_template('vps_detail.html', vps, container_status, snapshots, shares, shared_by, is_owner, **('vps', 'container_status', 'snapshots', 'shares', 'shared_by', 'is_owner'))

@login_required<code object vps_terminal at 0x7f7b78701bb0, file "Py-Fuscate", line 1234>'vps_terminal'
@login_required<code object vps_terminal at 0x7f7b78701bb0, file "Py-Fuscate", line 1234>'vps_terminal'(...)
def vps_terminal(vps_id):
    (vps, node) = get_node_for_vps(vps_id)
    if not vps:
        flash('VPS not found', 'error')
        return redirect(url_for('dashboard'))
    conn = None()
    is_owner = vps['user_id'] == session['user_id']
    is_shared = conn.execute('SELECT * FROM vps_shares WHERE vps_id = ? AND shared_with = ?', (vps_id, session['user_id'])).fetchone()
    conn.close()
    if not is_owner and is_shared and session.get('is_admin'):
        flash('VPS not found', 'error')
        return redirect(url_for('dashboard'))
    return None('terminal.html', vps, **('vps',))

@login_required<code object terminal_create_session at 0x7f7b78701d10, file "Py-Fuscate", line 1251>'terminal_create_session'
@login_required<code object terminal_create_session at 0x7f7b78701d10, file "Py-Fuscate", line 1251>'terminal_create_session'(...)
def terminal_create_session(vps_id):
    (vps, node) = get_node_for_vps(vps_id)
    if not vps:
        return (jsonify({
            'error': 'VPS not found' }), 404)
    cid = None['container_id']
    if not cid:
        return (jsonify({
            'error': 'Container not created yet' }), 400)
    if not None and node['is_local']:
        endpoint = f'''/api/container/{cid}/terminal/session?cols={request.args.get('cols', 80)}&rows={request.args.get('rows', 24)}'''
        (resp, code) = call_node_api(node['node_url'], node['api_key'], endpoint, 'POST', **('method',))
        if code != 200:
            return (jsonify(resp), code)
        return None(resp)
    cols = None.args.get('cols', 80, int, **('type',))
    rows = request.args.get('rows', 24, int, **('type',))
    (master_fd, slave_fd) = pty.openpty()

    try:
        import fcntl
        import termios
        win = struct.pack('HHHH', rows, cols, 0, 0)
        fcntl.ioctl(master_fd, termios.TIOCSWINSZ, win)
    finally:
        pass
    proc = subprocess.Popen([
        'lxc',
        'exec',
        cid,
        '--',
        '/bin/sh',
        '-c',
        'TERM=xterm-256color exec /bin/bash'], slave_fd, slave_fd, slave_fd, True, **('stdin', 'stdout', 'stderr', 'close_fds'))
    os.close(slave_fd)
    session_id = str(uuid.uuid4())
    terminal_sessions[session_id] = {
        'master_fd': master_fd,
        'proc': proc,
        'vps_id': vps_id }

    def _cleanup():
        proc.wait()
        time.sleep(0.3)
    
        try:
            os.close(master_fd)
        finally:
            pass
        terminal_sessions.pop(session_id, None)
        return None


    threading.Thread(_cleanup, True, **('target', 'daemon')).start()
    return jsonify({
        'session_id': session_id })

@login_required<code object terminal_input at 0x7f7b78701e70, file "Py-Fuscate", line 1294>'terminal_input'
@login_required<code object terminal_input at 0x7f7b78701e70, file "Py-Fuscate", line 1294>'terminal_input'(...)
def terminal_input(vps_id):
    (vps, node) = get_node_for_vps(vps_id)
    if not vps:
        return (jsonify({
            'error': 'VPS not found' }), 404)
    cid = None['container_id']
    # WARNING: Decompyle incomplete

@login_required<code object terminal_resize at 0x7f7b78701f20, file "Py-Fuscate", line 1323>'terminal_resize'
@login_required<code object terminal_resize at 0x7f7b78701f20, file "Py-Fuscate", line 1323>'terminal_resize'(...)
def terminal_resize(vps_id):
    (vps, node) = get_node_for_vps(vps_id)
    if not vps:
        return (jsonify({
            'error': 'VPS not found' }), 404)
    cid = None['container_id']
    if not node and node['is_local']:
        endpoint = f'''/api/container/{cid}/terminal/resize?session={request.args.get('session', '')}&cols={request.args.get('cols', 80)}&rows={request.args.get('rows', 24)}'''
        (resp, code) = call_node_api(node['node_url'], node['api_key'], endpoint, 'POST', **('method',))
        if code != 204:
            return (jsonify(resp), code)
        return None
    session_id = None.args.get('session')
    sess = terminal_sessions.get(session_id)
    if not sess:
        return (jsonify({
            'error': 'session not found' }), 404)
    cols = None.args.get('cols', 80, int, **('type',))
    rows = request.args.get('rows', 24, int, **('type',))

    try:
        import fcntl
        import termios
        win = struct.pack('HHHH', rows, cols, 0, 0)
        fcntl.ioctl(sess['master_fd'], termios.TIOCSWINSZ, win)
    finally:
        return ('', 204)
        return ('', 204)

@login_required<code object terminal_stream at 0x7f7b78702130, file "Py-Fuscate", line 1350>'terminal_stream'
@login_required<code object terminal_stream at 0x7f7b78702130, file "Py-Fuscate", line 1350>'terminal_stream'(...)
def terminal_stream(vps_id):
    (vps, node) = get_node_for_vps(vps_id)
    if not vps:
        return (jsonify({
            'error': 'VPS not found' }), 404)
    cid = None['container_id']
    if not node and node['is_local']:
        import requests as req
        url = f'''{node['node_url'].rstrip('/')}/api/container/{cid}/terminal/stream?session={request.args.get('session', '')}'''
        headers = {
            'X-API-Key': node['api_key'] }
        r = req.get(url, headers, True, 300, **('headers', 'stream', 'timeout'))
        if r.status_code != 200:
            return (jsonify(r.json()), r.status_code)
    
        def proxy_stream():
            for chunk in r.iter_content(4096, **('chunk_size',)):
                if chunk:
                    yield chunk.decode('replace', **('errors',))
            r.close()

        resp = Response(proxy_stream(), 'text/event-stream', **('mimetype',))
        resp.headers['Cache-Control'] = 'no-cache'
        resp.headers['X-Accel-Buffering'] = 'no'
        return resp
    session_id = None.args.get('session')
    sess = terminal_sessions.get(session_id)
    if not sess:
        return (jsonify({
            'error': 'session not found' }), 404)

    def generate():
        mfd = sess['master_fd']
        proc = sess['proc']
        last_keepalive = time.time()
        timeout = max(0, 15 - time.time() - last_keepalive)
        (r, _, _) = select.select([
            mfd], [], [], timeout)
    # WARNING: Decompyle incomplete

    return Response(generate(), 'text/event-stream', **('mimetype',))

@login_required<code object schedules at 0x7f7b787021e0, file "Py-Fuscate", line 1406>'schedules'
@login_required<code object schedules at 0x7f7b787021e0, file "Py-Fuscate", line 1406>'schedules'(...)
def schedules():
    conn = get_db()
    schedule_list = conn.execute('\n        SELECT s.*, v.container_name FROM vps_schedules s\n        JOIN vps v ON s.vps_id = v.id\n        WHERE s.user_id = ?\n        ORDER BY s.created_at DESC\n    ', (session['user_id'],)).fetchall()
    user_vps = conn.execute('SELECT * FROM vps WHERE user_id = ?', (session['user_id'],)).fetchall()
    conn.close()
    return render_template('schedules.html', schedule_list, user_vps, **('schedules', 'user_vps'))

@login_required<code object create_schedule at 0x7f7b78702290, file "Py-Fuscate", line 1419>'create_schedule'
@login_required<code object create_schedule at 0x7f7b78702290, file "Py-Fuscate", line 1419>'create_schedule'(...)
def create_schedule():
    vps_id = request.form.get('vps_id')
    action = request.form.get('action')
    time_val = request.form.get('time')
    days = request.form.get('days', 'everyday')
    if not all([
        vps_id,
        action,
        time_val]):
        flash('All fields required', 'error')
        return redirect(url_for('schedules'))
    conn = None()
    vps = conn.execute('SELECT * FROM vps WHERE id = ? AND user_id = ?', (vps_id, session['user_id'])).fetchone()
    if not vps:
        flash('VPS not found', 'error')
        conn.close()
        return redirect(url_for('schedules'))
    None.execute('INSERT INTO vps_schedules (vps_id, user_id, action, time, days) VALUES (?, ?, ?, ?, ?)', (vps_id, session['user_id'], action, time_val, days))
    conn.commit()
    conn.close()
    flash('Schedule created', 'success')
    return redirect(url_for('schedules'))

@login_required<code object toggle_schedule at 0x7f7b787023f0, file "Py-Fuscate", line 1441>'toggle_schedule'
@login_required<code object toggle_schedule at 0x7f7b787023f0, file "Py-Fuscate", line 1441>'toggle_schedule'(...)
def toggle_schedule(schedule_id):
    conn = get_db()
    schedule = conn.execute('SELECT * FROM vps_schedules WHERE id = ? AND user_id = ?', (schedule_id, session['user_id'])).fetchone()
    if not schedule:
        flash('Schedule not found', 'error')
        conn.close()
        return redirect(url_for('schedules'))
    new_val = 0 if None['enabled'] else 1
    conn.execute('UPDATE vps_schedules SET enabled = ? WHERE id = ?', (new_val, schedule_id))
    conn.commit()
    conn.close()
    flash('Schedule updated', 'success')
    return redirect(url_for('schedules'))

@login_required<code object delete_schedule at 0x7f7b787024a0, file "Py-Fuscate", line 1457>'delete_schedule'
@login_required<code object delete_schedule at 0x7f7b787024a0, file "Py-Fuscate", line 1457>'delete_schedule'(...)
def delete_schedule(schedule_id):
    conn = get_db()
    schedule = conn.execute('SELECT * FROM vps_schedules WHERE id = ? AND user_id = ?', (schedule_id, session['user_id'])).fetchone()
    if not schedule:
        flash('Schedule not found', 'error')
        conn.close()
        return redirect(url_for('schedules'))
    None.execute('DELETE FROM vps_schedules WHERE id = ?', (schedule_id,))
    conn.commit()
    conn.close()
    flash('Schedule deleted', 'success')
    return redirect(url_for('schedules'))

def check_schedules():

    try:
        datetime = datetime
        import datetime
        now = datetime.now()
        current_time = now.strftime('%H:%M')
        day_names = [
            'monday',
            'tuesday',
            'wednesday',
            'thursday',
            'friday',
            'saturday',
            'sunday']
        current_day = day_names[now.weekday()]
        conn = get_db()
        schedules = conn.execute('\n            SELECT s.*, v.container_id, v.container_name, v.status\n            FROM vps_schedules s\n            JOIN vps v ON s.vps_id = v.id\n            WHERE s.enabled = 1 AND s.time = ?\n        ', (current_time,)).fetchall()
        for schedule in schedules:
            days = schedule['days']
            if days == 'everyday' or current_day in days.split(','):
            
                try:
                    if schedule['action'] == 'start' and schedule['status'] != 'running':
                        lxc_start(vps['container_id'])
                        conn.execute('UPDATE vps SET status = ? WHERE id = ?', ('running', schedule['vps_id']))
                    elif schedule['action'] == 'stop' and schedule['status'] != 'stopped':
                        lxc_stop(vps['container_id'])
                        conn.execute('UPDATE vps SET status = ? WHERE id = ?', ('stopped', schedule['vps_id']))
                    elif schedule['action'] == 'restart':
                        lxc_restart(vps['container_id'])
                        conn.execute('UPDATE vps SET status = ? WHERE id = ?', ('running', schedule['vps_id']))
                finally:
                    continue
                    continue
                    continue
                    conn.commit()
                    conn.close()
                    return None
                    return None

def user_has_vps_access(vps_id, user_id, is_admin):
    conn = get_db()
    vps = conn.execute('SELECT * FROM vps WHERE id = ?', (vps_id,)).fetchone()
    if not vps:
        conn.close()
        return (None, None)
    if None['user_id'] == user_id or is_admin:
        conn.close()
        return (vps, None)
    shared = None.execute('SELECT 1 FROM vps_shares WHERE vps_id = ? AND shared_with = ?', (vps_id, user_id)).fetchone()
    conn.close()
    if shared:
        return (vps, None)

@login_required<code object file_manager at 0x7f7b787026b0, file "Py-Fuscate", line 1520>'file_manager'
@login_required<code object file_manager at 0x7f7b787026b0, file "Py-Fuscate", line 1520>'file_manager'(...)
def file_manager(vps_id):
    (vps, node) = get_node_for_vps(vps_id)
    if not vps:
        flash('VPS not found', 'error')
        return redirect(url_for('dashboard'))
    (access, _) = None(vps_id, session['user_id'], session.get('is_admin'))
    if not access:
        flash('VPS not found', 'error')
        return redirect(url_for('dashboard'))
    path = None.args.get('path', '/')
    if not path.startswith('/'):
        path = '/' + path
    files = []

    try:
        if not node and node['is_local']:
            (resp, code) = call_node_api(node['node_url'], node['api_key'], f'''/api/container/{vps['container_id']}/files''', 'POST', {
                'path': path }, **('method', 'data'))
            if code == 200:
                files = resp.get('files', [])
            else:
                (exit_code, output) = lxc_attach(vps['container_id'], f'''ls -la {path}''', 'root', **('user',))
                output = output.decode() if isinstance(output, bytes) else str(output)
                if exit_code == 0:
                    for line in output.strip().split('\n')[1:]:
                        parts = line.split(None, 8)
                        if len(parts) >= 9 and parts[8] not in ('.', '..'):
                            files.append({
                                'name': parts[8],
                                'is_dir': parts[0].startswith('d'),
                                'size': parts[4],
                                'permissions': parts[0] })
        else:
            flash('Error reading directory', 'error')
        return render_template('file_manager.html', vps, files, path, **('vps', 'files', 'current_path'))

@login_required<code object file_read at 0x7f7b78702760, file "Py-Fuscate", line 1553>'file_read'
@login_required<code object file_read at 0x7f7b78702760, file "Py-Fuscate", line 1553>'file_read'(...)
def file_read(vps_id):
    (vps, node) = get_node_for_vps(vps_id)
    if not vps:
        return (jsonify({
            'error': 'Not found' }), 404)
    (access, _) = None(vps_id, session['user_id'], session.get('is_admin'))
    if not access:
        return (jsonify({
            'error': 'Not found' }), 404)
    path = None.args.get('path', '')
    # WARNING: Decompyle incomplete

@login_required<code object file_write at 0x7f7b787028c0, file "Py-Fuscate", line 1576>'file_write'
@login_required<code object file_write at 0x7f7b787028c0, file "Py-Fuscate", line 1576>'file_write'(...)
def file_write(vps_id):
    (vps, node) = get_node_for_vps(vps_id)
    if not vps:
        return (jsonify({
            'error': 'Not found' }), 404)
    (access, _) = None(vps_id, session['user_id'], session.get('is_admin'))
    if not access:
        return (jsonify({
            'error': 'Not found' }), 404)
    data = None.get_json()
    path = data.get('path', '')
    content = data.get('content', '')
    # WARNING: Decompyle incomplete

@login_required<code object file_mkdir at 0x7f7b78702970, file "Py-Fuscate", line 1602>'file_mkdir'
@login_required<code object file_mkdir at 0x7f7b78702970, file "Py-Fuscate", line 1602>'file_mkdir'(...)
def file_mkdir(vps_id):
    (vps, node) = get_node_for_vps(vps_id)
    if not vps:
        return (jsonify({
            'error': 'Not found' }), 404)
    (access, _) = None(vps_id, session['user_id'], session.get('is_admin'))
    if not access:
        return (jsonify({
            'error': 'Not found' }), 404)
    data = None.get_json()
    path = data.get('path', '')
    # WARNING: Decompyle incomplete

@login_required<code object file_delete at 0x7f7b78702a20, file "Py-Fuscate", line 1625>'file_delete'
@login_required<code object file_delete at 0x7f7b78702a20, file "Py-Fuscate", line 1625>'file_delete'(...)
def file_delete(vps_id):
    (vps, node) = get_node_for_vps(vps_id)
    if not vps:
        return (jsonify({
            'error': 'Not found' }), 404)
    (access, _) = None(vps_id, session['user_id'], session.get('is_admin'))
    if not access:
        return (jsonify({
            'error': 'Not found' }), 404)
    data = None.get_json()
    path = data.get('path', '')
    # WARNING: Decompyle incomplete

@login_required<code object file_upload at 0x7f7b78702ce0, file "Py-Fuscate", line 1648>'file_upload'
@login_required<code object file_upload at 0x7f7b78702ce0, file "Py-Fuscate", line 1648>'file_upload'(...)
def file_upload(vps_id):
    (vps, node) = get_node_for_vps(vps_id)
    if not vps:
        flash('VPS not found', 'error')
        return redirect(url_for('file_manager', vps_id, **('vps_id',)))
    (access, _) = None(vps_id, session['user_id'], session.get('is_admin'))
    if not access:
        flash('VPS not found', 'error')
        return redirect(url_for('file_manager', vps_id, **('vps_id',)))
    path = None.form.get('path', '/')
    uploaded_file = request.files.get('file')
    if not uploaded_file:
        flash('No file selected', 'error')
        return redirect(url_for('file_manager', vps_id, path, **('vps_id', 'path')))
    filename = None.filename
    temp_path = f'''/tmp/{filename}'''
    uploaded_file.save(temp_path)
    remote_path = f'''{path.rstrip('/')}/{filename}'''
    # WARNING: Decompyle incomplete

@login_required<code object file_download at 0x7f7b78702d90, file "Py-Fuscate", line 1704>'file_download'
@login_required<code object file_download at 0x7f7b78702d90, file "Py-Fuscate", line 1704>'file_download'(...)
def file_download(vps_id):
    (vps, node) = get_node_for_vps(vps_id)
    if not vps:
        flash('VPS not found', 'error')
        return redirect(url_for('file_manager', vps_id, **('vps_id',)))
    (access, _) = None(vps_id, session['user_id'], session.get('is_admin'))
    if not access:
        flash('VPS not found', 'error')
        return redirect(url_for('file_manager', vps_id, **('vps_id',)))
    path = None.args.get('path', '')
    # WARNING: Decompyle incomplete

@login_required<code object process_manager at 0x7f7b78702ef0, file "Py-Fuscate", line 1737>'process_manager'
@login_required<code object process_manager at 0x7f7b78702ef0, file "Py-Fuscate", line 1737>'process_manager'(...)
def process_manager(vps_id):
    (vps, node) = get_node_for_vps(vps_id)
    if not vps:
        flash('VPS not found', 'error')
        return redirect(url_for('dashboard'))
    (access, _) = None(vps_id, session['user_id'], session.get('is_admin'))
    if not access:
        flash('VPS not found', 'error')
        return redirect(url_for('dashboard'))
    processes = None

    try:
        if not node and node['is_local']:
            (resp, code) = call_node_api(node['node_url'], node['api_key'], f'''/api/container/{vps['container_id']}/top''')
            if code == 200:
                processes = resp.get('processes', [])
            else:
                (exit_code, output) = lxc_attach(vps['container_id'], 'ps aux --sort=-%cpu', 'root', **('user',))
                if isinstance(output, bytes):
                    output = output.decode('utf-8', 'ignore', **('errors',))
                if exit_code == 0:
                    lines = output.strip().split('\n')
                    for line in lines[1:]:
                        parts = line.split(None, 10)
                        if len(parts) >= 11:
                            processes.append({
                                'pid': parts[1],
                                'user': parts[0],
                                'cpu': parts[2],
                                'mem': parts[3],
                                'command': parts[10] })
    
        return render_template('process_manager.html', vps, processes, **('vps', 'processes'))

@login_required<code object kill_process at 0x7f7b78702fa0, file "Py-Fuscate", line 1774>'kill_process'
@login_required<code object kill_process at 0x7f7b78702fa0, file "Py-Fuscate", line 1774>'kill_process'(...)
def kill_process(vps_id):
    (vps, node) = get_node_for_vps(vps_id)
    if not vps:
        return (jsonify({
            'error': 'Not found' }), 404)
    (access, _) = None(vps_id, session['user_id'], session.get('is_admin'))
    if not access:
        return (jsonify({
            'error': 'Not found' }), 404)
    data = None.get_json()
    pid = data.get('pid', '')
    # WARNING: Decompyle incomplete

@admin_required<code object admin_panel at 0x7f7b787031b0, file "Py-Fuscate", line 1797>'admin_panel'
@admin_required<code object admin_panel at 0x7f7b787031b0, file "Py-Fuscate", line 1797>'admin_panel'(...)
def admin_panel():
    conn = get_db()
    users = conn.execute('SELECT * FROM users').fetchall()
    all_vps = conn.execute('SELECT v.*, u.username FROM vps v JOIN users u ON v.user_id = u.id').fetchall()
    nodes = conn.execute('SELECT * FROM nodes ORDER BY is_local DESC, name ASC').fetchall()
    total_users = len(users)
    total_vps = len(all_vps)
    active_vps = len((lambda .0: [ v for v in .0 if v['status'] == 'running' ])(all_vps))
    expiring_count = conn.execute("SELECT COUNT(*) as c FROM vps WHERE expires_at IS NOT NULL AND expires_at > datetime('now') AND expires_at < datetime('now', '+7 days')").fetchone()['c']
    settings = get_settings()
    conn.close()
    return render_template('admin.html', users, all_vps, nodes, total_users, total_vps, active_vps, expiring_count, settings, **('users', 'vps_list', 'nodes', 'total_users', 'total_vps', 'active_vps', 'expiring_count', 'settings'))

def <lambda>():
    return get_rate_limit('heavy')

@limiter.limit<code object <lambda> at 0x7f7b78703260, file "Py-Fuscate", line 1815>'<lambda>'(...)<code object admin_create_vps at 0x7f7b787033c0, file "Py-Fuscate", line 1813>'admin_create_vps'
@limiter.limit<code object <lambda> at 0x7f7b78703260, file "Py-Fuscate", line 1815>'<lambda>'(...)<code object admin_create_vps at 0x7f7b787033c0, file "Py-Fuscate", line 1813>'admin_create_vps'(...)
@limiter.limit<code object <lambda> at 0x7f7b78703260, file "Py-Fuscate", line 1815>'<lambda>'(...)<code object admin_create_vps at 0x7f7b787033c0, file "Py-Fuscate", line 1813>'admin_create_vps'(...)(...)
def admin_create_vps():
    user_id = request.form.get('user_id')
    os_type = request.form.get('os_type', 'ubuntu-22.04')
    ram_mb = request.form.get('ram', '2048')
    ram = f'''{ram_mb}MB'''
    cpu_cores = request.form.get('cpu', '1')
    cpu = f'''{cpu_cores} vCPU'''
    disk_gb = request.form.get('disk', '20')
    disk = f'''{disk_gb}GB'''
    node_id = request.form.get('node_id')
    max_backups = request.form.get('max_backups', 0)
    if not user_id:
        flash('Please select a user', 'error')
        return redirect(url_for('admin_panel'))
    conn = None()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    if not user:
        flash('User not found', 'error')
        conn.close()
        return redirect(url_for('admin_panel'))
    user_vps_count = None.execute('SELECT COUNT(*) as count FROM vps WHERE user_id = ?', (user_id,)).fetchone()['count']
    settings = get_settings()
    if user_vps_count >= settings['max_vps_per_user']:
        flash(f'''User has reached the VPS limit ({settings['max_vps_per_user']})''', 'error')
        conn.close()
        return redirect(url_for('admin_panel'))
    if None:
        node = conn.execute('SELECT * FROM nodes WHERE id = ?', (node_id,)).fetchone()
    else:
        node = conn.execute('SELECT * FROM nodes WHERE is_local = 1 LIMIT 1').fetchone()
    if not node:
        flash('No node available', 'error')
        conn.close()
        return redirect(url_for('admin_panel'))
    container_name = None()
    image_map = {
        'ubuntu-22.04': '22.04',
        'ubuntu-24.04': '24.04',
        'ubuntu-26.04': '26.04' }
    image = image_map.get(os_type, '22.04')
    # WARNING: Decompyle incomplete

@login_required<code object transfer_vps at 0x7f7b78703520, file "Py-Fuscate", line 1888>'transfer_vps'
@login_required<code object transfer_vps at 0x7f7b78703520, file "Py-Fuscate", line 1888>'transfer_vps'(...)
def transfer_vps(vps_id):
    conn = get_db()
    vps = conn.execute('SELECT * FROM vps WHERE id = ?', (vps_id,)).fetchone()
    if not vps:
        flash('VPS not found', 'error')
        conn.close()
        return redirect(url_for('dashboard'))
    if not None['user_id'] != session['user_id'] and session.get('is_admin'):
        flash('VPS not found', 'error')
        conn.close()
        return redirect(url_for('dashboard'))
    target_username = None.form.get('target_username', '').strip()
    if not target_username:
        flash('Enter a username', 'error')
        conn.close()
        return redirect(url_for('vps_detail', vps_id, **('vps_id',)))
    target = None.execute('SELECT * FROM users WHERE username = ?', (target_username,)).fetchone()
    if not target:
        flash('User not found', 'error')
        conn.close()
        return redirect(url_for('vps_detail', vps_id, **('vps_id',)))
    if None['id'] == vps['user_id']:
        flash('VPS already belongs to this user', 'error')
        conn.close()
        return redirect(url_for('vps_detail', vps_id, **('vps_id',)))
    old_owner = None.execute('SELECT username FROM users WHERE id = ?', (vps['user_id'],)).fetchone()
    conn.execute('UPDATE vps SET user_id = ? WHERE id = ?', (target['id'], vps_id))
    conn.commit()
    conn.close()
    log_activity(session['user_id'], 'transfer_vps', 'vps', json.dumps({
        'vps': vps['container_name'],
        'from': old_owner['username'] if old_owner else '?',
        'to': target['username'] }), request.remote_addr)
    flash(f'''VPS transferred to {target['username']}''', 'success')
    return redirect(url_for('vps_detail', vps_id, **('vps_id',)))

@admin_required<code object admin_transfer_vps at 0x7f7b78703680, file "Py-Fuscate", line 1924>'admin_transfer_vps'
@admin_required<code object admin_transfer_vps at 0x7f7b78703680, file "Py-Fuscate", line 1924>'admin_transfer_vps'(...)
def admin_transfer_vps(vps_id):
    conn = get_db()
    vps = conn.execute('SELECT * FROM vps WHERE id = ?', (vps_id,)).fetchone()
    if not vps:
        flash('VPS not found', 'error')
        conn.close()
        return redirect(url_for('admin_all_vps'))
    target_username = None.form.get('target_username', '').strip()
    if not target_username:
        flash('Enter a username', 'error')
        conn.close()
        return redirect(url_for('admin_vps_detail', vps_id, **('vps_id',)))
    target = None.execute('SELECT * FROM users WHERE username = ?', (target_username,)).fetchone()
    if not target:
        flash('User not found', 'error')
        conn.close()
        return redirect(url_for('admin_vps_detail', vps_id, **('vps_id',)))
    if None['id'] == vps['user_id']:
        flash('VPS already belongs to this user', 'error')
        conn.close()
        return redirect(url_for('admin_vps_detail', vps_id, **('vps_id',)))
    old_owner = None.execute('SELECT username FROM users WHERE id = ?', (vps['user_id'],)).fetchone()
    conn.execute('UPDATE vps SET user_id = ? WHERE id = ?', (target['id'], vps_id))
    conn.commit()
    conn.close()
    log_activity(session['user_id'], 'transfer_vps', 'vps', json.dumps({
        'vps': vps['container_name'],
        'from': old_owner['username'] if old_owner else '?',
        'to': target['username'] }), request.remote_addr)
    flash(f'''VPS transferred to {target['username']}''', 'success')
    return redirect(url_for('admin_vps_detail', vps_id, **('vps_id',)))

@login_required<code object share_vps at 0x7f7b78703730, file "Py-Fuscate", line 1956>'share_vps'
@login_required<code object share_vps at 0x7f7b78703730, file "Py-Fuscate", line 1956>'share_vps'(...)
def share_vps(vps_id):
    conn = get_db()
    vps = conn.execute('SELECT * FROM vps WHERE id = ?', (vps_id,)).fetchone()
    if not vps:
        flash('VPS not found', 'error')
        conn.close()
        return redirect(url_for('dashboard'))
    if not None['user_id'] != session['user_id'] and session.get('is_admin'):
        flash('VPS not found', 'error')
        conn.close()
        return redirect(url_for('dashboard'))
    target_username = None.form.get('target_username', '').strip()
    if not target_username:
        flash('Enter a username', 'error')
        conn.close()
        return redirect(url_for('vps_detail', vps_id, **('vps_id',)))
    target = None.execute('SELECT * FROM users WHERE username = ?', (target_username,)).fetchone()
    if not target:
        flash('User not found', 'error')
        conn.close()
        return redirect(url_for('vps_detail', vps_id, **('vps_id',)))
    if None['id'] == vps['user_id']:
        flash('Cannot share with yourself', 'error')
        conn.close()
        return redirect(url_for('vps_detail', vps_id, **('vps_id',)))
    existing = None.execute('SELECT * FROM vps_shares WHERE vps_id = ? AND shared_with = ?', (vps_id, target['id'])).fetchone()
    if existing:
        flash(f'''Already shared with {target['username']}''', 'error')
        conn.close()
        return redirect(url_for('vps_detail', vps_id, **('vps_id',)))
    None.execute('INSERT INTO vps_shares (vps_id, shared_with, shared_by) VALUES (?, ?, ?)', (vps_id, target['id'], session['user_id']))
    conn.commit()
    conn.close()
    log_activity(session['user_id'], 'share_vps', 'vps', json.dumps({
        'vps': vps['container_name'],
        'shared_with': target['username'] }), request.remote_addr)
    flash(f'''VPS shared with {target['username']}''', 'success')
    return redirect(url_for('vps_detail', vps_id, **('vps_id',)))

@login_required<code object unshare_vps at 0x7f7b787037e0, file "Py-Fuscate", line 1997>'unshare_vps'
@login_required<code object unshare_vps at 0x7f7b787037e0, file "Py-Fuscate", line 1997>'unshare_vps'(...)
def unshare_vps(vps_id, share_id):
    conn = get_db()
    vps = conn.execute('SELECT * FROM vps WHERE id = ?', (vps_id,)).fetchone()
    if not vps:
        flash('VPS not found', 'error')
        conn.close()
        return redirect(url_for('dashboard'))
    if not None['user_id'] != session['user_id'] and session.get('is_admin'):
        flash('VPS not found', 'error')
        conn.close()
        return redirect(url_for('dashboard'))
    share = None.execute('SELECT * FROM vps_shares WHERE id = ? AND vps_id = ?', (share_id, vps_id)).fetchone()
    if not share:
        flash('Share not found', 'error')
        conn.close()
        return redirect(url_for('vps_detail', vps_id, **('vps_id',)))
    None.execute('DELETE FROM vps_shares WHERE id = ?', (share_id,))
    conn.commit()
    conn.close()
    flash('Share removed', 'success')
    return redirect(url_for('vps_detail', vps_id, **('vps_id',)))

@admin_required<code object admin_share_vps at 0x7f7b78703940, file "Py-Fuscate", line 2020>'admin_share_vps'
@admin_required<code object admin_share_vps at 0x7f7b78703940, file "Py-Fuscate", line 2020>'admin_share_vps'(...)
def admin_share_vps(vps_id):
    conn = get_db()
    vps = conn.execute('SELECT * FROM vps WHERE id = ?', (vps_id,)).fetchone()
    if not vps:
        flash('VPS not found', 'error')
        conn.close()
        return redirect(url_for('admin_all_vps'))
    target_username = None.form.get('target_username', '').strip()
    if not target_username:
        flash('Enter a username', 'error')
        conn.close()
        return redirect(url_for('admin_vps_detail', vps_id, **('vps_id',)))
    target = None.execute('SELECT * FROM users WHERE username = ?', (target_username,)).fetchone()
    if not target:
        flash('User not found', 'error')
        conn.close()
        return redirect(url_for('admin_vps_detail', vps_id, **('vps_id',)))
    if None['id'] == vps['user_id']:
        flash('Cannot share with yourself', 'error')
        conn.close()
        return redirect(url_for('admin_vps_detail', vps_id, **('vps_id',)))
    existing = None.execute('SELECT * FROM vps_shares WHERE vps_id = ? AND shared_with = ?', (vps_id, target['id'])).fetchone()
    if existing:
        flash(f'''Already shared with {target['username']}''', 'error')
        conn.close()
        return redirect(url_for('admin_vps_detail', vps_id, **('vps_id',)))
    None.execute('INSERT INTO vps_shares (vps_id, shared_with, shared_by) VALUES (?, ?, ?)', (vps_id, target['id'], session['user_id']))
    conn.commit()
    conn.close()
    log_activity(session['user_id'], 'share_vps', 'vps', json.dumps({
        'vps': vps['container_name'],
        'shared_with': target['username'] }), request.remote_addr)
    flash(f'''VPS shared with {target['username']}''', 'success')
    return redirect(url_for('admin_vps_detail', vps_id, **('vps_id',)))

@admin_required<code object admin_unshare_vps at 0x7f7b787039f0, file "Py-Fuscate", line 2057>'admin_unshare_vps'
@admin_required<code object admin_unshare_vps at 0x7f7b787039f0, file "Py-Fuscate", line 2057>'admin_unshare_vps'(...)
def admin_unshare_vps(vps_id, share_id):
    conn = get_db()
    share = conn.execute('SELECT * FROM vps_shares WHERE id = ? AND vps_id = ?', (share_id, vps_id)).fetchone()
    if not share:
        flash('Share not found', 'error')
        conn.close()
        return redirect(url_for('admin_vps_detail', vps_id, **('vps_id',)))
    None.execute('DELETE FROM vps_shares WHERE id = ?', (share_id,))
    conn.commit()
    conn.close()
    flash('Share removed', 'success')
    return redirect(url_for('admin_vps_detail', vps_id, **('vps_id',)))

def <lambda>():
    return get_rate_limit('heavy')

@limiter.limit<code object <lambda> at 0x7f7b78703aa0, file "Py-Fuscate", line 2073>'<lambda>'(...)<code object start_vps at 0x7f7b78703b50, file "Py-Fuscate", line 2071>'start_vps'
@limiter.limit<code object <lambda> at 0x7f7b78703aa0, file "Py-Fuscate", line 2073>'<lambda>'(...)<code object start_vps at 0x7f7b78703b50, file "Py-Fuscate", line 2071>'start_vps'(...)
@limiter.limit<code object <lambda> at 0x7f7b78703aa0, file "Py-Fuscate", line 2073>'<lambda>'(...)<code object start_vps at 0x7f7b78703b50, file "Py-Fuscate", line 2071>'start_vps'(...)(...)
def start_vps(vps_id):
    raise NotImplementedError('BODY NOT RECOVERED')

def <lambda>():
    return get_rate_limit('heavy')

@limiter.limit<code object <lambda> at 0x7f7b78703c00, file "Py-Fuscate", line 2105>'<lambda>'(...)<code object stop_vps at 0x7f7b78703cb0, file "Py-Fuscate", line 2103>'stop_vps'
@limiter.limit<code object <lambda> at 0x7f7b78703c00, file "Py-Fuscate", line 2105>'<lambda>'(...)<code object stop_vps at 0x7f7b78703cb0, file "Py-Fuscate", line 2103>'stop_vps'(...)
@limiter.limit<code object <lambda> at 0x7f7b78703c00, file "Py-Fuscate", line 2105>'<lambda>'(...)<code object stop_vps at 0x7f7b78703cb0, file "Py-Fuscate", line 2103>'stop_vps'(...)(...)
def stop_vps(vps_id):
    raise NotImplementedError('BODY NOT RECOVERED')

def <lambda>():
    return get_rate_limit('heavy')

@limiter.limit<code object <lambda> at 0x7f7b78703d60, file "Py-Fuscate", line 2137>'<lambda>'(...)<code object restart_vps at 0x7f7b78703e10, file "Py-Fuscate", line 2135>'restart_vps'
@limiter.limit<code object <lambda> at 0x7f7b78703d60, file "Py-Fuscate", line 2137>'<lambda>'(...)<code object restart_vps at 0x7f7b78703e10, file "Py-Fuscate", line 2135>'restart_vps'(...)
@limiter.limit<code object <lambda> at 0x7f7b78703d60, file "Py-Fuscate", line 2137>'<lambda>'(...)<code object restart_vps at 0x7f7b78703e10, file "Py-Fuscate", line 2135>'restart_vps'(...)(...)
def restart_vps(vps_id):
    raise NotImplementedError('BODY NOT RECOVERED')

@login_required<code object regen_ssh at 0x7f7b78703ec0, file "Py-Fuscate", line 2167>'regen_ssh'
@login_required<code object regen_ssh at 0x7f7b78703ec0, file "Py-Fuscate", line 2167>'regen_ssh'(...)
def regen_ssh(vps_id):
    raise NotImplementedError('BODY NOT RECOVERED')

@admin_required<code object admin_regen_ssh at 0x7f7b78714030, file "Py-Fuscate", line 2223>'admin_regen_ssh'
@admin_required<code object admin_regen_ssh at 0x7f7b78714030, file "Py-Fuscate", line 2223>'admin_regen_ssh'(...)
def admin_regen_ssh(vps_id):
    raise NotImplementedError('BODY NOT RECOVERED')

def <lambda>():
    return get_rate_limit('heavy')

@limiter.limit<code object <lambda> at 0x7f7b787140e0, file "Py-Fuscate", line 2274>'<lambda>'(...)<code object delete_vps at 0x7f7b78714190, file "Py-Fuscate", line 2272>'delete_vps'
@limiter.limit<code object <lambda> at 0x7f7b787140e0, file "Py-Fuscate", line 2274>'<lambda>'(...)<code object delete_vps at 0x7f7b78714190, file "Py-Fuscate", line 2272>'delete_vps'(...)
@limiter.limit<code object <lambda> at 0x7f7b787140e0, file "Py-Fuscate", line 2274>'<lambda>'(...)<code object delete_vps at 0x7f7b78714190, file "Py-Fuscate", line 2272>'delete_vps'(...)(...)
def delete_vps(vps_id):
    raise NotImplementedError('BODY NOT RECOVERED')

@admin_required<code object admin_update_vps at 0x7f7b78714240, file "Py-Fuscate", line 2298>'admin_update_vps'
@admin_required<code object admin_update_vps at 0x7f7b78714240, file "Py-Fuscate", line 2298>'admin_update_vps'(...)
def admin_update_vps(vps_id):
    (vps, node) = get_node_for_vps(vps_id)
    if not vps:
        flash('VPS not found', 'error')
        return redirect(url_for('admin_all_vps'))
    ram_raw = None.form.get('ram', '').strip()
    cpu_raw = request.form.get('cpu', '').strip()
    disk_raw = request.form.get('disk', '').strip()
    max_backups = request.form.get('max_backups', '').strip()
    ram = f'''{ram_raw}MB''' if ram_raw else ''
    cpu = cpu_raw if cpu_raw else ''
    disk = f'''{disk_raw}GB''' if disk_raw else ''
    # WARNING: Decompyle incomplete

def <lambda>():
    return get_rate_limit('heavy')

@limiter.limit<code object <lambda> at 0x7f7b787142f0, file "Py-Fuscate", line 2363>'<lambda>'(...)<code object admin_delete_vps at 0x7f7b787143a0, file "Py-Fuscate", line 2361>'admin_delete_vps'
@limiter.limit<code object <lambda> at 0x7f7b787142f0, file "Py-Fuscate", line 2363>'<lambda>'(...)<code object admin_delete_vps at 0x7f7b787143a0, file "Py-Fuscate", line 2361>'admin_delete_vps'(...)
@limiter.limit<code object <lambda> at 0x7f7b787142f0, file "Py-Fuscate", line 2363>'<lambda>'(...)<code object admin_delete_vps at 0x7f7b787143a0, file "Py-Fuscate", line 2361>'admin_delete_vps'(...)(...)
def admin_delete_vps(vps_id):
    raise NotImplementedError('BODY NOT RECOVERED')

def <lambda>():
    return get_rate_limit('heavy')

@limiter.limit<code object <lambda> at 0x7f7b78714450, file "Py-Fuscate", line 2388>'<lambda>'(...)<code object admin_start_vps at 0x7f7b78714500, file "Py-Fuscate", line 2386>'admin_start_vps'
@limiter.limit<code object <lambda> at 0x7f7b78714450, file "Py-Fuscate", line 2388>'<lambda>'(...)<code object admin_start_vps at 0x7f7b78714500, file "Py-Fuscate", line 2386>'admin_start_vps'(...)
@limiter.limit<code object <lambda> at 0x7f7b78714450, file "Py-Fuscate", line 2388>'<lambda>'(...)<code object admin_start_vps at 0x7f7b78714500, file "Py-Fuscate", line 2386>'admin_start_vps'(...)(...)
def admin_start_vps(vps_id):
    raise NotImplementedError('BODY NOT RECOVERED')

def <lambda>():
    return get_rate_limit('heavy')

@limiter.limit<code object <lambda> at 0x7f7b787145b0, file "Py-Fuscate", line 2412>'<lambda>'(...)<code object admin_stop_vps at 0x7f7b78714660, file "Py-Fuscate", line 2410>'admin_stop_vps'
@limiter.limit<code object <lambda> at 0x7f7b787145b0, file "Py-Fuscate", line 2412>'<lambda>'(...)<code object admin_stop_vps at 0x7f7b78714660, file "Py-Fuscate", line 2410>'admin_stop_vps'(...)
@limiter.limit<code object <lambda> at 0x7f7b787145b0, file "Py-Fuscate", line 2412>'<lambda>'(...)<code object admin_stop_vps at 0x7f7b78714660, file "Py-Fuscate", line 2410>'admin_stop_vps'(...)(...)
def admin_stop_vps(vps_id):
    raise NotImplementedError('BODY NOT RECOVERED')

def <lambda>():
    return get_rate_limit('heavy')

@limiter.limit<code object <lambda> at 0x7f7b78714710, file "Py-Fuscate", line 2436>'<lambda>'(...)<code object admin_restart_vps at 0x7f7b787147c0, file "Py-Fuscate", line 2434>'admin_restart_vps'
@limiter.limit<code object <lambda> at 0x7f7b78714710, file "Py-Fuscate", line 2436>'<lambda>'(...)<code object admin_restart_vps at 0x7f7b787147c0, file "Py-Fuscate", line 2434>'admin_restart_vps'(...)
@limiter.limit<code object <lambda> at 0x7f7b78714710, file "Py-Fuscate", line 2436>'<lambda>'(...)<code object admin_restart_vps at 0x7f7b787147c0, file "Py-Fuscate", line 2434>'admin_restart_vps'(...)(...)
def admin_restart_vps(vps_id):
    raise NotImplementedError('BODY NOT RECOVERED')

def <lambda>():
    return get_rate_limit('heavy')

@limiter.limit<code object <lambda> at 0x7f7b78714870, file "Py-Fuscate", line 2460>'<lambda>'(...)<code object admin_reinstall_vps at 0x7f7b787149d0, file "Py-Fuscate", line 2458>'admin_reinstall_vps'
@limiter.limit<code object <lambda> at 0x7f7b78714870, file "Py-Fuscate", line 2460>'<lambda>'(...)<code object admin_reinstall_vps at 0x7f7b787149d0, file "Py-Fuscate", line 2458>'admin_reinstall_vps'(...)
@limiter.limit<code object <lambda> at 0x7f7b78714870, file "Py-Fuscate", line 2460>'<lambda>'(...)<code object admin_reinstall_vps at 0x7f7b787149d0, file "Py-Fuscate", line 2458>'admin_reinstall_vps'(...)(...)
def admin_reinstall_vps(vps_id):
    (vps, node) = get_node_for_vps(vps_id)
    if not vps:
        flash('VPS not found', 'error')
        return redirect(url_for('admin_all_vps'))
    os_type = None.form.get('os_type', vps['os_type'])
    image_map = {
        'ubuntu-22.04': '22.04',
        'ubuntu-24.04': '24.04',
        'ubuntu-26.04': '26.04' }
    image = image_map.get(os_type, '22.04')
    # WARNING: Decompyle incomplete

def <lambda>():
    return get_rate_limit('heavy')

@limiter.limit<code object <lambda> at 0x7f7b78714a80, file "Py-Fuscate", line 2510>'<lambda>'(...)<code object reinstall_vps at 0x7f7b78714b30, file "Py-Fuscate", line 2508>'reinstall_vps'
@limiter.limit<code object <lambda> at 0x7f7b78714a80, file "Py-Fuscate", line 2510>'<lambda>'(...)<code object reinstall_vps at 0x7f7b78714b30, file "Py-Fuscate", line 2508>'reinstall_vps'(...)
@limiter.limit<code object <lambda> at 0x7f7b78714a80, file "Py-Fuscate", line 2510>'<lambda>'(...)<code object reinstall_vps at 0x7f7b78714b30, file "Py-Fuscate", line 2508>'reinstall_vps'(...)(...)
def reinstall_vps(vps_id):
    (vps, node) = get_node_for_vps(vps_id)
    if vps or vps['user_id'] != session['user_id']:
        flash('VPS not found', 'error')
        return redirect(url_for('dashboard'))
    os_type = None.form.get('os_type', vps['os_type'])
    image_map = {
        'ubuntu-22.04': '22.04',
        'ubuntu-24.04': '24.04',
        'ubuntu-26.04': '26.04' }
    image = image_map.get(os_type, '22.04')
    # WARNING: Decompyle incomplete

@admin_required<code object admin_vps_detail at 0x7f7b78714be0, file "Py-Fuscate", line 2560>'admin_vps_detail'
@admin_required<code object admin_vps_detail at 0x7f7b78714be0, file "Py-Fuscate", line 2560>'admin_vps_detail'(...)
def admin_vps_detail(vps_id):
    conn = get_db()
    vps = conn.execute('SELECT v.*, u.username FROM vps v JOIN users u ON v.user_id = u.id WHERE v.id = ?', (vps_id,)).fetchone()
    if not vps:
        flash('VPS not found', 'error')
        conn.close()
        return redirect(url_for('admin_all_vps'))
    shares = None.execute('\n        SELECT s.*, u.username FROM vps_shares s\n        JOIN users u ON s.shared_with = u.id\n        WHERE s.vps_id = ?\n    ', (vps_id,)).fetchall()
    conn.close()
    snapshots = []
    container_status = 'unknown'
    if vps['container_id']:
        (vps_data, node) = get_node_for_vps(vps_id)
        snapshots = _get_snapshots(vps['container_id'], node)
        if not node and node['is_local']:
            (resp, code) = call_node_api(node['node_url'], node['api_key'], f'''/api/container/{vps['container_id']}/status''')
            if code == 200:
                container_status = resp.get('state', 'unknown')
            else:
                container_status = 'not_found'
        else:
        
            try:
                container_status = lxc_status(vps['container_id'])
            finally:
                pass
            container_status = 'not_found'
            return render_template('admin_vps_detail.html', vps, container_status, snapshots, shares, **('vps', 'container_status', 'snapshots', 'shares'))

def <lambda>():
    return get_rate_limit('api')

@limiter.limit<code object <lambda> at 0x7f7b78714c90, file "Py-Fuscate", line 2594>'<lambda>'(...)<code object api_vps_status at 0x7f7b78714d40, file "Py-Fuscate", line 2592>'api_vps_status'
@limiter.limit<code object <lambda> at 0x7f7b78714c90, file "Py-Fuscate", line 2594>'<lambda>'(...)<code object api_vps_status at 0x7f7b78714d40, file "Py-Fuscate", line 2592>'api_vps_status'(...)
@limiter.limit<code object <lambda> at 0x7f7b78714c90, file "Py-Fuscate", line 2594>'<lambda>'(...)<code object api_vps_status at 0x7f7b78714d40, file "Py-Fuscate", line 2592>'api_vps_status'(...)(...)
def api_vps_status(vps_id):
    # pycdc looped and was truncated; see 121_api_vps_status.dis for the disassembly

@login_required<code object port_forwarding at 0x7f7b78714df0, file "Py-Fuscate", line 2623>'port_forwarding'
@login_required<code object port_forwarding at 0x7f7b78714df0, file "Py-Fuscate", line 2623>'port_forwarding'(...)
def port_forwarding():
    conn = get_db()
    forwards = conn.execute('\n        SELECT pf.*, v.container_name, v.status as vps_status\n        FROM port_forwards pf\n        JOIN vps v ON pf.vps_id = v.id\n        WHERE pf.user_id = ?\n        ORDER BY pf.created_at DESC\n    ', (session['user_id'],)).fetchall()
    user_vps = conn.execute('SELECT * FROM vps WHERE user_id = ? AND status = "running"', (session['user_id'],)).fetchall()
    shared_vps = conn.execute("\n        SELECT v.* FROM vps v\n        JOIN vps_shares s ON v.id = s.vps_id\n        WHERE s.shared_with = ? AND v.status = 'running'\n    ", (session['user_id'],)).fetchall()
    user_vps = list(user_vps) + list(shared_vps)
    settings = get_settings()
    conn.close()
    allocated = settings['max_ports_per_user']
    used = len(forwards)
    available = allocated - used
    return render_template('ports.html', forwards, user_vps, allocated, used, available, **('forwards', 'user_vps', 'allocated', 'used', 'available'))

@login_required<code object create_port_forward at 0x7f7b78714f50, file "Py-Fuscate", line 2649>'create_port_forward'
@login_required<code object create_port_forward at 0x7f7b78714f50, file "Py-Fuscate", line 2649>'create_port_forward'(...)
def create_port_forward():
    vps_id = request.form.get('vps_id')
    local_port = request.form.get('local_port')
    if not all([
        vps_id,
        local_port]):
        flash('All fields are required', 'error')
        return redirect(url_for('port_forwarding'))
    conn = None()
    vps = conn.execute('SELECT * FROM vps WHERE id = ? AND (user_id = ? OR id IN (SELECT vps_id FROM vps_shares WHERE shared_with = ?))', (vps_id, session['user_id'], session['user_id'])).fetchone()
    if vps or vps['status'] != 'running':
        flash('VPS must be running', 'error')
        conn.close()
        return redirect(url_for('port_forwarding'))
    settings = None()
    method = settings['port_forwarding_method'] if 'port_forwarding_method' in settings.keys() else 'serveo'
    # WARNING: Decompyle incomplete

@login_required<code object delete_port_forward at 0x7f7b787150b0, file "Py-Fuscate", line 2763>'delete_port_forward'
@login_required<code object delete_port_forward at 0x7f7b787150b0, file "Py-Fuscate", line 2763>'delete_port_forward'(...)
def delete_port_forward(port_id):
    conn = get_db()
    forward = conn.execute('SELECT * FROM port_forwards WHERE id = ? AND (user_id = ? OR vps_id IN (SELECT vps_id FROM vps_shares WHERE shared_with = ?))', (port_id, session['user_id'], session['user_id'])).fetchone()
    if forward:
        method = forward['method'] if 'method' in forward.keys() else 'serveo'
        if method == 'ipv4':
            socat_pid = forward['socat_pid'] if 'socat_pid' in forward.keys() else None
            external_port = forward['remote_port']
            (vps_data, node) = get_node_for_vps(forward['vps_id'])
            if node['is_local']:
                stop_socat_local(external_port, socat_pid)
            else:
            
                try:
                    call_node_api(node['node_url'], node['api_key'], '/api/socat/stop', 'POST', {
                        'port': external_port,
                        'pid': socat_pid }, **('method', 'data'))
                finally:
                    pass
                conn.execute('DELETE FROM port_forwards WHERE id = ?', (port_id,))
                conn.commit()
                flash('Port forwarding rule deleted', 'success')
                conn.close()
                return redirect(url_for('port_forwarding'))

@login_required<code object system_logs at 0x7f7b78715160, file "Py-Fuscate", line 2789>'system_logs'
@login_required<code object system_logs at 0x7f7b78715160, file "Py-Fuscate", line 2789>'system_logs'(...)
def system_logs():
    conn = get_db()
    if session.get('is_admin'):
        logs = conn.execute('\n            SELECT al.*, u.username FROM activity_log al\n            JOIN users u ON al.user_id = u.id\n            ORDER BY al.created_at DESC LIMIT 500\n        ').fetchall()
    else:
        logs = conn.execute('\n            SELECT al.*, u.username FROM activity_log al\n            JOIN users u ON al.user_id = u.id\n            WHERE al.user_id = ?\n            ORDER BY al.created_at DESC LIMIT 500\n        ', (session['user_id'],)).fetchall()
    conn.close()
    return render_template('logs.html', logs, session.get('is_admin', 0), **('logs', 'is_admin'))

@admin_required<code object clear_logs at 0x7f7b78715210, file "Py-Fuscate", line 2808>'clear_logs'
@admin_required<code object clear_logs at 0x7f7b78715210, file "Py-Fuscate", line 2808>'clear_logs'(...)
def clear_logs():
    conn = get_db()
    conn.execute('DELETE FROM system_logs')
    conn.commit()
    conn.close()
    add_log('info', 'System logs cleared', 'system')
    flash('Logs cleared', 'success')
    return redirect(url_for('system_logs'))

@login_required<code object notifications at 0x7f7b787152c0, file "Py-Fuscate", line 2818>'notifications'
@login_required<code object notifications at 0x7f7b787152c0, file "Py-Fuscate", line 2818>'notifications'(...)
def notifications():
    conn = get_db()
    logs = conn.execute('\n        SELECT al.*, u.username FROM activity_log al\n        JOIN users u ON al.user_id = u.id\n        WHERE al.user_id = ?\n        ORDER BY al.created_at DESC LIMIT 50\n    ', (session['user_id'],)).fetchall()
    conn.close()
    return render_template('notifications.html', logs, **('logs',))

@admin_required<code object admin_users at 0x7f7b78715370, file "Py-Fuscate", line 2830>'admin_users'
@admin_required<code object admin_users at 0x7f7b78715370, file "Py-Fuscate", line 2830>'admin_users'(...)
def admin_users():
    conn = get_db()
    users = conn.execute('SELECT * FROM users ORDER BY created_at DESC').fetchall()
    conn.close()
    return render_template('users.html', users, **('users',))

@admin_required<code object promote_user at 0x7f7b787154d0, file "Py-Fuscate", line 2837>'promote_user'
@admin_required<code object promote_user at 0x7f7b787154d0, file "Py-Fuscate", line 2837>'promote_user'(...)
def promote_user(user_id):
    conn = get_db()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    if not user:
        flash('User not found', 'error')
        conn.close()
        return redirect(url_for('admin_users'))
    if None['is_admin']:
        flash('User is already an admin', 'error')
        conn.close()
        return redirect(url_for('admin_users'))
    None.execute('UPDATE users SET is_admin = 1, role = ? WHERE id = ?', ('admin', user_id))
    conn.commit()
    conn.close()
    log_activity(session['user_id'], 'promote_user', 'admin', json.dumps({
        'user': user['username'] }), request.remote_addr)
    add_log('info', f'''User promoted to admin: {user['username']}''', 'admin')
    flash(f'''{user['username']} is now an admin''', 'success')
    return redirect(url_for('admin_users'))

@admin_required<code object demote_user at 0x7f7b78715580, file "Py-Fuscate", line 2857>'demote_user'
@admin_required<code object demote_user at 0x7f7b78715580, file "Py-Fuscate", line 2857>'demote_user'(...)
def demote_user(user_id):
    conn = get_db()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    if not user:
        flash('User not found', 'error')
        conn.close()
        return redirect(url_for('admin_users'))
    if None['id'] == session['user_id']:
        flash('Cannot demote yourself', 'error')
        conn.close()
        return redirect(url_for('admin_users'))
    if None['role'] == 'owner':
        flash('Cannot demote the owner', 'error')
        conn.close()
        return redirect(url_for('admin_users'))
    None.execute('UPDATE users SET is_admin = 0, role = ? WHERE id = ?', ('user', user_id))
    conn.commit()
    conn.close()
    log_activity(session['user_id'], 'demote_user', 'admin', json.dumps({
        'user': user['username'] }), request.remote_addr)
    add_log('info', f'''Admin demoted: {user['username']}''', 'admin')
    flash(f'''{user['username']} is no longer an admin''', 'success')
    return redirect(url_for('admin_users'))

@admin_required<code object ban_user at 0x7f7b78715630, file "Py-Fuscate", line 2881>'ban_user'
@admin_required<code object ban_user at 0x7f7b78715630, file "Py-Fuscate", line 2881>'ban_user'(...)
def ban_user(user_id):
    conn = get_db()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    if not user:
        flash('User not found', 'error')
        conn.close()
        return redirect(url_for('admin_users'))
    if None['is_admin']:
        flash('Cannot ban an admin', 'error')
        conn.close()
        return redirect(url_for('admin_users'))
    if None['id'] == session['user_id']:
        flash('Cannot ban yourself', 'error')
        conn.close()
        return redirect(url_for('admin_users'))
    None.execute('UPDATE users SET is_banned = 1 WHERE id = ?', (user_id,))
    conn.commit()
    conn.close()
    log_activity(session['user_id'], 'ban_user', 'admin', json.dumps({
        'user': user['username'] }), request.remote_addr)
    add_log('warning', f'''User banned: {user['username']}''', 'admin')
    flash(f'''{user['username']} has been banned''', 'success')
    return redirect(url_for('admin_users'))

@admin_required<code object unban_user at 0x7f7b787156e0, file "Py-Fuscate", line 2905>'unban_user'
@admin_required<code object unban_user at 0x7f7b787156e0, file "Py-Fuscate", line 2905>'unban_user'(...)
def unban_user(user_id):
    conn = get_db()
    user = conn.execute('SELECT * FROM users WHERE id = ?', (user_id,)).fetchone()
    if not user:
        flash('User not found', 'error')
        conn.close()
        return redirect(url_for('admin_users'))
    None.execute('UPDATE users SET is_banned = 0 WHERE id = ?', (user_id,))
    conn.commit()
    conn.close()
    log_activity(session['user_id'], 'unban_user', 'admin', json.dumps({
        'user': user['username'] }), request.remote_addr)
    add_log('info', f'''User unbanned: {user['username']}''', 'admin')
    flash(f'''{user['username']} has been unbanned''', 'success')
    return redirect(url_for('admin_users'))

@admin_required<code object admin_all_vps at 0x7f7b78715790, file "Py-Fuscate", line 2921>'admin_all_vps'
@admin_required<code object admin_all_vps at 0x7f7b78715790, file "Py-Fuscate", line 2921>'admin_all_vps'(...)
def admin_all_vps():
    conn = get_db()
    all_vps = conn.execute('SELECT v.*, u.username FROM vps v JOIN users u ON v.user_id = u.id ORDER BY v.created_at DESC').fetchall()
    conn.close()
    return render_template('all_vps.html', all_vps, **('vps_list',))

@login_required<code object os_icons at 0x7f7b78715840, file "Py-Fuscate", line 2928>'os_icons'
@login_required<code object os_icons at 0x7f7b78715840, file "Py-Fuscate", line 2928>'os_icons'(...)
def os_icons():
    return render_template('os_icons.html')

@admin_required<code object api_docs at 0x7f7b787158f0, file "Py-Fuscate", line 2932>'api_docs'
@admin_required<code object api_docs at 0x7f7b787158f0, file "Py-Fuscate", line 2932>'api_docs'(...)
@admin_required<code object api_docs at 0x7f7b787158f0, file "Py-Fuscate", line 2932>'api_docs'(...)(...)
def api_docs():
    return render_template('api_docs.html')

@login_required<code object system_info at 0x7f7b787159a0, file "Py-Fuscate", line 2937>'system_info'
@login_required<code object system_info at 0x7f7b787159a0, file "Py-Fuscate", line 2937>'system_info'(...)
def system_info():
    import platform
    cpu_percent = psutil.cpu_percent(0.1, **('interval',))
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    info = {
        'platform': platform.platform(),
        'python_version': platform.python_version(),
        'hostname': platform.node(),
        'cpu_count': psutil.cpu_count(),
        'cpu_percent': cpu_percent,
        'ram_total': round(ram.total / 1073741824, 1),
        'ram_used': round(ram.used / 1073741824, 1),
        'ram_percent': ram.percent,
        'disk_total': round(disk.total / 1073741824, 1),
        'disk_used': round(disk.used / 1073741824, 1),
        'disk_percent': disk.percent,
        'lxd_version': lxc_get_version() }
    return render_template('system_info.html', info, **('info',))

@admin_required<code object node_management at 0x7f7b78715a50, file "Py-Fuscate", line 2959>'node_management'
@admin_required<code object node_management at 0x7f7b78715a50, file "Py-Fuscate", line 2959>'node_management'(...)
def node_management():
    conn = get_db()
    nodes = conn.execute('SELECT * FROM nodes ORDER BY is_local DESC, name ASC').fetchall()
    cpu = psutil.cpu_percent(0.1, **('interval',))
    ram = psutil.virtual_memory().percent
    local_node = conn.execute('SELECT * FROM nodes WHERE is_local = 1').fetchone()
    if local_node:
        conn.execute('UPDATE nodes SET cpu_usage = ?, ram_usage = ? WHERE is_local = 1', (cpu, ram))
        total_vps = conn.execute('SELECT COUNT(*) as c FROM vps').fetchone()['c']
        conn.execute('UPDATE nodes SET vps_count = ? WHERE is_local = 1', (total_vps,))
        conn.commit()
    nodes = conn.execute('SELECT * FROM nodes ORDER BY is_local DESC, name ASC').fetchall()
    conn.close()
    return render_template('nodes.html', nodes, cpu, ram, **('nodes', 'cpu', 'ram'))

@admin_required<code object add_local_node at 0x7f7b78715bb0, file "Py-Fuscate", line 2975>'add_local_node'
@admin_required<code object add_local_node at 0x7f7b78715bb0, file "Py-Fuscate", line 2975>'add_local_node'(...)
def add_local_node():
    conn = get_db()
    existing = conn.execute('SELECT * FROM nodes WHERE is_local = 1').fetchone()
    if existing:
        flash('Local node already exists', 'error')
        conn.close()
        return redirect(url_for('node_management'))
    import platform
    hostname = platform.node()
    conn.execute('INSERT INTO nodes (name, hostname, node_url, api_key, max_vps, is_local, status) VALUES (?, ?, ?, ?, ?, ?, ?)', ('Local', hostname, '', '', 500, 1, 'online'))
    conn.commit()
    conn.close()
    flash('Local node added', 'success')
    return redirect(url_for('node_management'))

@admin_required<code object add_node at 0x7f7b78715c60, file "Py-Fuscate", line 2992>'add_node'
@admin_required<code object add_node at 0x7f7b78715c60, file "Py-Fuscate", line 2992>'add_node'(...)
def add_node():
    name = request.form.get('name')
    hostname = request.form.get('hostname')
    node_url = request.form.get('node_url', '')
    api_key = request.form.get('api_key', '')
    max_vps = request.form.get('max_vps', 500)
    if not name or hostname:
        flash('Name and hostname are required', 'error')
        return redirect(url_for('node_management'))
    if None:
        (resp, code) = call_node_api(node_url, api_key, '/api/health')
        if code != 200 or resp.get('error'):
            flash(f'''Cannot connect to node: {resp.get('error', 'Connection failed')}''', 'error')
            return redirect(url_for('node_management'))
        conn = None()
        conn.execute('INSERT INTO nodes (name, hostname, node_url, api_key, max_vps, is_local) VALUES (?, ?, ?, ?, ?, 0)', (name, hostname, node_url, api_key, max_vps))
        conn.commit()
        conn.close()
        flash('Node added successfully', 'success')
        return redirect(url_for('node_management'))

@admin_required<code object edit_node at 0x7f7b78715dc0, file "Py-Fuscate", line 3016>'edit_node'
@admin_required<code object edit_node at 0x7f7b78715dc0, file "Py-Fuscate", line 3016>'edit_node'(...)
def edit_node():
    node_id = request.form.get('node_id')
    name = request.form.get('name')
    hostname = request.form.get('hostname')
    node_url = request.form.get('node_url', '')
    api_key = request.form.get('api_key', '')
    max_vps = request.form.get('max_vps', 500)
    if not node_id and name or hostname:
        flash('Name and hostname are required', 'error')
        return redirect(url_for('node_management'))
    conn = None()
    node = conn.execute('SELECT * FROM nodes WHERE id = ?', (node_id,)).fetchone()
    if not node:
        flash('Node not found', 'error')
        conn.close()
        return redirect(url_for('node_management'))
    None.execute('UPDATE nodes SET name = ?, hostname = ?, node_url = ?, api_key = ?, max_vps = ? WHERE id = ?', (name, hostname, node_url, api_key, max_vps, node_id))
    conn.commit()
    conn.close()
    flash('Node updated successfully', 'success')
    return redirect(url_for('node_management'))

@admin_required<code object delete_node at 0x7f7b78715e70, file "Py-Fuscate", line 3040>'delete_node'
@admin_required<code object delete_node at 0x7f7b78715e70, file "Py-Fuscate", line 3040>'delete_node'(...)
def delete_node(node_id):
    conn = get_db()
    node = conn.execute('SELECT * FROM nodes WHERE id = ?', (node_id,)).fetchone()
    if not node:
        flash('Node not found', 'error')
        conn.close()
        return redirect(url_for('node_management'))
    if None['is_local']:
        flash('Cannot delete local node', 'error')
        conn.close()
        return redirect(url_for('node_management'))
    vps_count = None.execute('SELECT COUNT(*) as c FROM vps WHERE node_id = ?', (node_id,)).fetchone()['c']
    if vps_count > 0:
        flash('Node still has VPS. Delete them first.', 'error')
        conn.close()
        return redirect(url_for('node_management'))
    None.execute('DELETE FROM nodes WHERE id = ?', (node_id,))
    conn.commit()
    conn.close()
    flash('Node deleted', 'success')
    return redirect(url_for('node_management'))

@admin_required<code object panel_settings at 0x7f7b78715fd0, file "Py-Fuscate", line 3064>'panel_settings'
@admin_required<code object panel_settings at 0x7f7b78715fd0, file "Py-Fuscate", line 3064>'panel_settings'(...)
def panel_settings():
    conn = get_db()
    settings = get_settings()
    if request.method == 'POST':
        site_name = request.form.get('site_name', settings['site_name'])
        site_description = request.form.get('site_description', settings['site_description'])
        footer_text = request.form.get('footer_text', settings['footer_text'])
        timezone = request.form.get('timezone', settings['timezone'])
        registration_enabled = 1 if request.form.get('registration_enabled') else 0
        cpu_threshold = request.form.get('cpu_threshold', 90)
        ram_threshold = request.form.get('ram_threshold', 90)
        max_vps = request.form.get('max_vps_per_user', 5)
        max_ports = request.form.get('max_ports_per_user', 20)
        rate_limit_auth = request.form.get('rate_limit_auth', 10)
        rate_limit_api = request.form.get('rate_limit_api', 60)
        rate_limit_heavy = request.form.get('rate_limit_heavy', 5)
        port_forwarding_method = request.form.get('port_forwarding_method', 'serveo')
        public_ipv4 = request.form.get('public_ipv4', '')
        default_vps_days = request.form.get('default_vps_days', 0)
        hostname_prefix = request.form.get('hostname_prefix', 'vps')
        icon_path = settings['icon_path'] if 'icon_path' in settings.keys() else ''
        if request.form.get('remove_icon'):
            if icon_path and icon_path.startswith('/static/uploads/'):
                import os
                old_file = os.path.join(app.root_path, icon_path.lstrip('/'))
                if os.path.exists(old_file):
                
                    try:
                        os.remove(old_file)
                    finally:
                        pass
                    icon_path = ''
                    icon_file = request.files.get('icon_file')
                    if icon_file and icon_file.filename:
                        import os
                        allowed_exts = {
                            '.png',
                            '.gif'}
                        ext = os.path.splitext(icon_file.filename.lower())[1]
                        if ext not in allowed_exts:
                            flash('Only PNG and GIF files are allowed', 'error')
                            conn.close()
                            return redirect(url_for('panel_settings'))
                        import uuid
                        filename = f'''icon_{uuid.uuid4().hex[:12]}{ext}'''
                        filepath = os.path.join(app.root_path, 'static', 'uploads', filename)
                        os.makedirs(os.path.dirname(filepath), True, **('exist_ok',))
                        icon_file.save(filepath)
                        if icon_path and icon_path.startswith('/static/uploads/'):
                            old_file = os.path.join(app.root_path, icon_path.lstrip('/'))
                            if os.path.exists(old_file):
                            
                                try:
                                    os.remove(old_file)
                                finally:
                                    pass
                                icon_path = f'''/static/uploads/{filename}'''
                                conn.execute('UPDATE settings SET site_name = ?, site_description = ?, footer_text = ?,\n                       timezone = ?, registration_enabled = ?, cpu_threshold = ?, ram_threshold = ?,\n                       max_vps_per_user = ?, max_ports_per_user = ?, icon_path = ?,\n                       rate_limit_auth = ?, rate_limit_api = ?, rate_limit_heavy = ?,\n                       port_forwarding_method = ?, public_ipv4 = ?, default_vps_days = ?,\n                       hostname_prefix = ? WHERE id = ?', (site_name, site_description, footer_text, timezone, registration_enabled, cpu_threshold, ram_threshold, max_vps, max_ports, icon_path, rate_limit_auth, rate_limit_api, rate_limit_heavy, port_forwarding_method, public_ipv4, default_vps_days, hostname_prefix, settings['id']))
                                conn.commit()
                                add_log('info', 'Panel settings updated', 'settings')
                                flash('Settings saved successfully', 'success')
                                conn.close()
                                return render_template('settings.html', get_settings(), sorted(zoneinfo.available_timezones()), **('settings', 'timezones'))

@app.route'/api/favicon'(...)<code object get_favicon at 0x7f7b78716080, file "Py-Fuscate", line 3138>'get_favicon'
def get_favicon():
    settings = get_settings()
    icon_path = settings['icon_path'] if 'icon_path' in settings.keys() else ''
    if icon_path:
        return jsonify({
            'icon': icon_path })
    return None({
        'icon': '' })

def <lambda>():
    return get_rate_limit('api')

@limiter.limit<code object <lambda> at 0x7f7b78716130, file "Py-Fuscate", line 3147>'<lambda>'(...)<code object system_stats at 0x7f7b787161e0, file "Py-Fuscate", line 3145>'system_stats'
@limiter.limit<code object <lambda> at 0x7f7b78716130, file "Py-Fuscate", line 3147>'<lambda>'(...)<code object system_stats at 0x7f7b787161e0, file "Py-Fuscate", line 3145>'system_stats'(...)
@limiter.limit<code object <lambda> at 0x7f7b78716130, file "Py-Fuscate", line 3147>'<lambda>'(...)<code object system_stats at 0x7f7b787161e0, file "Py-Fuscate", line 3145>'system_stats'(...)(...)
def system_stats():
    cpu = psutil.cpu_percent(0.1, **('interval',))
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    return jsonify({
        'cpu_percent': cpu,
        'ram_percent': ram.percent,
        'ram_used': round(ram.used / 1073741824, 1),
        'ram_total': round(ram.total / 1073741824, 1),
        'disk_percent': disk.percent,
        'disk_used': round(disk.used / 1073741824, 1),
        'disk_total': round(disk.total / 1073741824, 1) })

def <lambda>():
    return get_rate_limit('api')

@limiter.limit<code object <lambda> at 0x7f7b78716290, file "Py-Fuscate", line 3163>'<lambda>'(...)<code object vps_stats at 0x7f7b78716340, file "Py-Fuscate", line 3161>'vps_stats'
@limiter.limit<code object <lambda> at 0x7f7b78716290, file "Py-Fuscate", line 3163>'<lambda>'(...)<code object vps_stats at 0x7f7b78716340, file "Py-Fuscate", line 3161>'vps_stats'(...)
@limiter.limit<code object <lambda> at 0x7f7b78716290, file "Py-Fuscate", line 3163>'<lambda>'(...)<code object vps_stats at 0x7f7b78716340, file "Py-Fuscate", line 3161>'vps_stats'(...)(...)
def vps_stats(vps_id):
    # pycdc looped and was truncated; see 147_vps_stats.dis for the disassembly

def admin_api_required(f):

    def decorated(*args, **kwargs):
        api_key = request.headers.get('X-API-Key')
        if not api_key:
            return (jsonify({
                'error': 'Missing API key' }), 401)
        conn = None()
        admin = conn.execute('SELECT * FROM users WHERE is_admin = 1 AND api_key = ?', (api_key,)).fetchone()
        conn.close()
        if not admin:
            return (jsonify({
                'error': 'Invalid API key' }), 401)
    # WARNING: Decompyle incomplete

    decorated = None(decorated)
    return decorated

@admin_api_required<code object local_api_health at 0x7f7b78716550, file "Py-Fuscate", line 3215>'local_api_health'
@admin_api_required<code object local_api_health at 0x7f7b78716550, file "Py-Fuscate", line 3215>'local_api_health'(...)
def local_api_health():
    # WARNING: Decompyle incomplete

@admin_api_required<code object local_api_info at 0x7f7b78716600, file "Py-Fuscate", line 3223>'local_api_info'
@admin_api_required<code object local_api_info at 0x7f7b78716600, file "Py-Fuscate", line 3223>'local_api_info'(...)
def local_api_info():
    import platform
    cpu = psutil.cpu_percent(0.1, **('interval',))
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    return jsonify({
        'cpu_percent': cpu,
        'ram_used': round(ram.used / 1073741824, 1),
        'ram_total': round(ram.total / 1073741824, 1),
        'disk_used': round(disk.used / 1073741824, 1),
        'disk_total': round(disk.total / 1073741824, 1),
        'lxd_version': lxc_get_version(),
        'hostname': platform.node(),
        'platform': platform.platform() })

@admin_api_required<code object local_api_containers at 0x7f7b787166b0, file "Py-Fuscate", line 3240>'local_api_containers'
@admin_api_required<code object local_api_containers at 0x7f7b787166b0, file "Py-Fuscate", line 3240>'local_api_containers'(...)
def local_api_containers():
    containers = lxc_list_all()
    result = []
    for c in containers:
        result.append({
            'id': c.id,
            'name': c.name,
            'status': c.status,
            'image': c.image.tags[0] if c.image.tags else str(c.image.id)[:12] })
    return jsonify({
        'containers': result })

@admin_api_required<code object local_api_container_create at 0x7f7b78716810, file "Py-Fuscate", line 3253>'local_api_container_create'
@admin_api_required<code object local_api_container_create at 0x7f7b78716810, file "Py-Fuscate", line 3253>'local_api_container_create'(...)
def local_api_container_create():
    # pycdc looped and was truncated; see 152_local_api_container_create.dis for the disassembly

@admin_api_required<code object local_api_container_start at 0x7f7b787168c0, file "Py-Fuscate", line 3269>'local_api_container_start'
@admin_api_required<code object local_api_container_start at 0x7f7b787168c0, file "Py-Fuscate", line 3269>'local_api_container_start'(...)
def local_api_container_start(container_id):
    # WARNING: Decompyle incomplete

@admin_api_required<code object local_api_container_stop at 0x7f7b78716970, file "Py-Fuscate", line 3277>'local_api_container_stop'
@admin_api_required<code object local_api_container_stop at 0x7f7b78716970, file "Py-Fuscate", line 3277>'local_api_container_stop'(...)
def local_api_container_stop(container_id):
    # WARNING: Decompyle incomplete

@admin_api_required<code object local_api_container_restart at 0x7f7b78716a20, file "Py-Fuscate", line 3285>'local_api_container_restart'
@admin_api_required<code object local_api_container_restart at 0x7f7b78716a20, file "Py-Fuscate", line 3285>'local_api_container_restart'(...)
def local_api_container_restart(container_id):
    # WARNING: Decompyle incomplete

@admin_api_required<code object local_api_container_delete at 0x7f7b78716ad0, file "Py-Fuscate", line 3293>'local_api_container_delete'
@admin_api_required<code object local_api_container_delete at 0x7f7b78716ad0, file "Py-Fuscate", line 3293>'local_api_container_delete'(...)
def local_api_container_delete(container_id):
    # WARNING: Decompyle incomplete

@admin_api_required<code object local_api_container_update at 0x7f7b78716b80, file "Py-Fuscate", line 3302>'local_api_container_update'
@admin_api_required<code object local_api_container_update at 0x7f7b78716b80, file "Py-Fuscate", line 3302>'local_api_container_update'(...)
def local_api_container_update(container_id):
    # WARNING: Decompyle incomplete

@admin_api_required<code object local_api_container_status at 0x7f7b78716c30, file "Py-Fuscate", line 3320>'local_api_container_status'
@admin_api_required<code object local_api_container_status at 0x7f7b78716c30, file "Py-Fuscate", line 3320>'local_api_container_status'(...)
def local_api_container_status(container_id):
    # WARNING: Decompyle incomplete

@admin_api_required<code object local_api_container_stats at 0x7f7b78716ce0, file "Py-Fuscate", line 3328>'local_api_container_stats'
@admin_api_required<code object local_api_container_stats at 0x7f7b78716ce0, file "Py-Fuscate", line 3328>'local_api_container_stats'(...)
def local_api_container_stats(container_id):
    # WARNING: Decompyle incomplete

@admin_api_required<code object local_api_container_regen_ssh at 0x7f7b78716e40, file "Py-Fuscate", line 3336>'local_api_container_regen_ssh'
@admin_api_required<code object local_api_container_regen_ssh at 0x7f7b78716e40, file "Py-Fuscate", line 3336>'local_api_container_regen_ssh'(...)
def local_api_container_regen_ssh(container_id):
    # WARNING: Decompyle incomplete

@admin_api_required<code object local_api_container_exec at 0x7f7b78716fa0, file "Py-Fuscate", line 3360>'local_api_container_exec'
@admin_api_required<code object local_api_container_exec at 0x7f7b78716fa0, file "Py-Fuscate", line 3360>'local_api_container_exec'(...)
def local_api_container_exec(container_id):
    data = request.get_json()
    command = data.get('command', 'echo hello')
    # WARNING: Decompyle incomplete

@admin_api_required<code object local_api_container_ip at 0x7f7b78717050, file "Py-Fuscate", line 3372>'local_api_container_ip'
@admin_api_required<code object local_api_container_ip at 0x7f7b78717050, file "Py-Fuscate", line 3372>'local_api_container_ip'(...)
def local_api_container_ip(container_id):
    # WARNING: Decompyle incomplete

@admin_api_required<code object local_api_vps_set_expiry at 0x7f7b78717100, file "Py-Fuscate", line 3380>'local_api_vps_set_expiry'
@admin_api_required<code object local_api_vps_set_expiry at 0x7f7b78717100, file "Py-Fuscate", line 3380>'local_api_vps_set_expiry'(...)
def local_api_vps_set_expiry(vps_id):
    # WARNING: Decompyle incomplete

@admin_api_required<code object local_api_socat_start at 0x7f7b78717260, file "Py-Fuscate", line 3403>'local_api_socat_start'
@admin_api_required<code object local_api_socat_start at 0x7f7b78717260, file "Py-Fuscate", line 3403>'local_api_socat_start'(...)
def local_api_socat_start():
    # pycdc looped and was truncated; see 164_local_api_socat_start.dis for the disassembly

@admin_api_required<code object local_api_socat_stop at 0x7f7b78717310, file "Py-Fuscate", line 3421>'local_api_socat_stop'
@admin_api_required<code object local_api_socat_stop at 0x7f7b78717310, file "Py-Fuscate", line 3421>'local_api_socat_stop'(...)
def local_api_socat_stop():
    # pycdc looped and was truncated; see 165_local_api_socat_stop.dis for the disassembly

@admin_api_required<code object local_api_image_export at 0x7f7b787173c0, file "Py-Fuscate", line 3433>'local_api_image_export'
@admin_api_required<code object local_api_image_export at 0x7f7b787173c0, file "Py-Fuscate", line 3433>'local_api_image_export'(...)
def local_api_image_export(image_tag):
    # WARNING: Decompyle incomplete

@admin_api_required<code object local_api_image_import at 0x7f7b78717520, file "Py-Fuscate", line 3440>'local_api_image_import'
@admin_api_required<code object local_api_image_import at 0x7f7b78717520, file "Py-Fuscate", line 3440>'local_api_image_import'(...)
def local_api_image_import():
    # WARNING: Decompyle incomplete

@admin_api_required<code object local_api_files at 0x7f7b787175d0, file "Py-Fuscate", line 3451>'local_api_files'
@admin_api_required<code object local_api_files at 0x7f7b787175d0, file "Py-Fuscate", line 3451>'local_api_files'(...)
def local_api_files(container_id):
    # WARNING: Decompyle incomplete

@admin_api_required<code object local_api_file_read at 0x7f7b78717730, file "Py-Fuscate", line 3469>'local_api_file_read'
@admin_api_required<code object local_api_file_read at 0x7f7b78717730, file "Py-Fuscate", line 3469>'local_api_file_read'(...)
def local_api_file_read(container_id):
    # WARNING: Decompyle incomplete

@admin_api_required<code object local_api_file_write at 0x7f7b78717890, file "Py-Fuscate", line 3481>'local_api_file_write'
@admin_api_required<code object local_api_file_write at 0x7f7b78717890, file "Py-Fuscate", line 3481>'local_api_file_write'(...)
def local_api_file_write(container_id):
    # WARNING: Decompyle incomplete

@admin_api_required<code object local_api_file_delete at 0x7f7b78717940, file "Py-Fuscate", line 3493>'local_api_file_delete'
@admin_api_required<code object local_api_file_delete at 0x7f7b78717940, file "Py-Fuscate", line 3493>'local_api_file_delete'(...)
def local_api_file_delete(container_id):
    # WARNING: Decompyle incomplete

@admin_api_required<code object local_api_file_mkdir at 0x7f7b787179f0, file "Py-Fuscate", line 3503>'local_api_file_mkdir'
@admin_api_required<code object local_api_file_mkdir at 0x7f7b787179f0, file "Py-Fuscate", line 3503>'local_api_file_mkdir'(...)
def local_api_file_mkdir(container_id):
    # WARNING: Decompyle incomplete

@admin_api_required<code object local_api_top at 0x7f7b78717b50, file "Py-Fuscate", line 3513>'local_api_top'
@admin_api_required<code object local_api_top at 0x7f7b78717b50, file "Py-Fuscate", line 3513>'local_api_top'(...)
def local_api_top(container_id):
    # WARNING: Decompyle incomplete

@admin_api_required<code object local_api_kill_process at 0x7f7b78717c00, file "Py-Fuscate", line 3532>'local_api_kill_process'
@admin_api_required<code object local_api_kill_process at 0x7f7b78717c00, file "Py-Fuscate", line 3532>'local_api_kill_process'(...)
def local_api_kill_process(container_id):
    # WARNING: Decompyle incomplete

def check_expirations():
    import threading
    time.sleep(60)
    # WARNING: Decompyle incomplete

def _get_snapshots(container_id, node):
    snapshots = []

    try:
        if not node and node['is_local']:
            (resp, code) = call_node_api(node['node_url'], node['api_key'], f'''/api/container/{container_id}/snapshots''')
            if code == 200:
                snapshots = resp.get('snapshots', [])
            return snapshots
        return snapshots
        (code, resp) = _lxd_request('GET', f'''/1.0/containers/{container_id}/snapshots?recursion=1''')
        if code == 200:
            for s in resp.get('metadata', []):
                snapshots.append({
                    'name': s.get('name', ''),
                    'created_at': s.get('created_at', ''),
                    'stateful': s.get('stateful', False) })
    finally:
        return snapshots
        return snapshots
        return snapshots

@login_required<code object create_backup at 0x7f7b78717ec0, file "Py-Fuscate", line 3619>'create_backup'
@login_required<code object create_backup at 0x7f7b78717ec0, file "Py-Fuscate", line 3619>'create_backup'(...)
def create_backup(vps_id):
    (vps, node) = get_node_for_vps(vps_id)
    if vps or vps['user_id'] != session['user_id']:
        flash('VPS not found', 'error')
        return redirect(url_for('dashboard'))
    if None['max_backups'] == 0:
        flash('Backups are disabled for this VPS', 'error')
        return redirect(url_for('vps_detail', vps_id, **('vps_id',)))
    # WARNING: Decompyle incomplete

@login_required<code object restore_backup at 0x7f7b787200e0, file "Py-Fuscate", line 3652>'restore_backup'
@login_required<code object restore_backup at 0x7f7b787200e0, file "Py-Fuscate", line 3652>'restore_backup'(...)
def restore_backup(vps_id, snap_name):
    (vps, node) = get_node_for_vps(vps_id)
    if vps or vps['user_id'] != session['user_id']:
        flash('VPS not found', 'error')
        return redirect(url_for('dashboard'))
    container_id = None['container_id']
    container_name = vps['container_name']
    # WARNING: Decompyle incomplete

@login_required<code object delete_backup at 0x7f7b78720190, file "Py-Fuscate", line 3682>'delete_backup'
@login_required<code object delete_backup at 0x7f7b78720190, file "Py-Fuscate", line 3682>'delete_backup'(...)
def delete_backup(vps_id, snap_name):
    raise NotImplementedError('BODY NOT RECOVERED')

@admin_required<code object admin_create_backup at 0x7f7b78720240, file "Py-Fuscate", line 3704>'admin_create_backup'
@admin_required<code object admin_create_backup at 0x7f7b78720240, file "Py-Fuscate", line 3704>'admin_create_backup'(...)
def admin_create_backup(vps_id):
    (vps_data, node) = get_node_for_vps(vps_id)
    if not vps_data:
        flash('VPS not found', 'error')
        return redirect(url_for('admin_all_vps'))
    if None['max_backups'] == 0:
        flash('Backups are disabled for this VPS', 'error')
        return redirect(url_for('admin_vps_detail', vps_id, **('vps_id',)))
    # WARNING: Decompyle incomplete

@admin_required<code object admin_restore_backup at 0x7f7b787202f0, file "Py-Fuscate", line 3736>'admin_restore_backup'
@admin_required<code object admin_restore_backup at 0x7f7b787202f0, file "Py-Fuscate", line 3736>'admin_restore_backup'(...)
def admin_restore_backup(vps_id, snap_name):
    (vps_data, node) = get_node_for_vps(vps_id)
    if not vps_data:
        flash('VPS not found', 'error')
        return redirect(url_for('admin_all_vps'))
    container_id = None['container_id']
    container_name = vps_data['container_name']
    # WARNING: Decompyle incomplete

@admin_required<code object admin_delete_backup at 0x7f7b787203a0, file "Py-Fuscate", line 3765>'admin_delete_backup'
@admin_required<code object admin_delete_backup at 0x7f7b787203a0, file "Py-Fuscate", line 3765>'admin_delete_backup'(...)
def admin_delete_backup(vps_id, snap_name):
    raise NotImplementedError('BODY NOT RECOVERED')

@admin_required<code object set_vps_expiry at 0x7f7b78720450, file "Py-Fuscate", line 3787>'set_vps_expiry'
@admin_required<code object set_vps_expiry at 0x7f7b78720450, file "Py-Fuscate", line 3787>'set_vps_expiry'(...)
def set_vps_expiry(vps_id):
    conn = get_db()
    vps = conn.execute('SELECT * FROM vps WHERE id = ?', (vps_id,)).fetchone()
    if not vps:
        flash('VPS not found', 'error')
        conn.close()
        return redirect(url_for('admin_all_vps'))
    expires_at = None.form.get('expires_at', '')
    if expires_at:
        conn.execute('UPDATE vps SET expires_at = ? WHERE id = ?', (expires_at, vps_id))
        flash(f'''Expiration set to {expires_at}''', 'success')
    else:
        conn.execute('UPDATE vps SET expires_at = NULL WHERE id = ?', (vps_id,))
        flash('Expiration cleared', 'success')
    conn.commit()
    conn.close()
    return redirect(url_for('admin_vps_detail', vps_id, **('vps_id',)))

@admin_required<code object clear_vps_expiry at 0x7f7b78720500, file "Py-Fuscate", line 3806>'clear_vps_expiry'
@admin_required<code object clear_vps_expiry at 0x7f7b78720500, file "Py-Fuscate", line 3806>'clear_vps_expiry'(...)
def clear_vps_expiry(vps_id):
    conn = get_db()
    conn.execute('UPDATE vps SET expires_at = NULL WHERE id = ?', (vps_id,))
    conn.commit()
    conn.close()
    flash('Expiration cleared', 'success')
    return redirect(url_for('admin_vps_detail', vps_id, **('vps_id',)))

@admin_required<code object admin_usage at 0x7f7b78720660, file "Py-Fuscate", line 3816>'admin_usage'
@admin_required<code object admin_usage at 0x7f7b78720660, file "Py-Fuscate", line 3816>'admin_usage'(...)
def admin_usage():
    conn = get_db()
    usage = conn.execute("\n        SELECT u.id, u.username, u.created_at as user_created,\n            COUNT(v.id) as vps_count,\n            SUM(CASE WHEN v.status = 'running' THEN 1 ELSE 0 END) as running_count,\n            SUM(CASE WHEN v.status != 'running' THEN 1 ELSE 0 END) as stopped_count,\n            COALESCE(SUM(CAST(REPLACE(REPLACE(v.ram, 'GB', ''), 'MB', '') AS REAL)), 0) as total_ram,\n            COALESCE(SUM(CAST(REPLACE(v.cpu, ' vCPU', '') AS INTEGER)), 0) as total_cpu,\n            COALESCE(SUM(CAST(REPLACE(v.disk, 'GB', '') AS REAL)), 0) as total_disk\n        FROM users u\n        LEFT JOIN vps v ON u.id = v.user_id\n        GROUP BY u.id\n        ORDER BY total_ram DESC\n    ").fetchall()
    user_live_stats = { }
    for u in usage:
        uid = u['id']
        user_vps = conn.execute('SELECT id, container_id, node_id, status FROM vps WHERE user_id = ?', (uid,)).fetchall()
        live_cpu = 0
        live_ram_mb = 0
        live_disk_gb = 0
        for v in user_vps:
            if not v['status'] != 'running' or v['container_id']:
                continue
        
            try:
                (vps_data, node) = get_node_for_vps(v['id'])
                if node['is_local']:
                    stats = lxc_get_stats(v['container_id'])
                    live_cpu += stats.get('cpu_percent', 0)
                    live_ram_mb += stats.get('memory_used', 0) // 1048576
                else:
                    (resp, code) = call_node_api(node['node_url'], node['api_key'], f'''/api/container/{v['container_id']}/stats''')
                    if not code == 200 and resp.get('error'):
                        live_cpu += resp.get('cpu_percent', 0)
                        live_ram_mb += resp.get('memory_used', 0) // 1048576
                continue
                user_live_stats[uid] = {
                    'live_cpu': round(live_cpu, 1),
                    'live_ram_mb': live_ram_mb }
                continue
                totals = conn.execute("\n        SELECT\n            COUNT(*) as total_vps,\n            SUM(CASE WHEN status = 'running' THEN 1 ELSE 0 END) as running,\n            COALESCE(SUM(CAST(REPLACE(REPLACE(ram, 'GB', ''), 'MB', '') AS REAL)), 0) as total_ram,\n            COALESCE(SUM(CAST(REPLACE(cpu, ' vCPU', '') AS INTEGER)), 0) as total_cpu,\n            COALESCE(SUM(CAST(REPLACE(disk, 'GB', '') AS REAL)), 0) as total_disk\n        FROM vps\n    ").fetchone()
                conn.close()
                return render_template('usage.html', usage, totals, user_live_stats, **('usage', 'totals', 'live_stats'))

@admin_required<code object admin_expiring at 0x7f7b78720710, file "Py-Fuscate", line 3870>'admin_expiring'
@admin_required<code object admin_expiring at 0x7f7b78720710, file "Py-Fuscate", line 3870>'admin_expiring'(...)
def admin_expiring():
    conn = get_db()
    expiring = conn.execute("\n        SELECT v.*, u.username,\n            CAST(julianday(v.expires_at) - julianday('now') AS INTEGER) as days_left\n        FROM vps v\n        JOIN users u ON v.user_id = u.id\n        WHERE v.expires_at IS NOT NULL\n        ORDER BY v.expires_at ASC\n    ").fetchall()
    conn.close()
    return render_template('expiring_vps.html', expiring, **('vps_list',))

def schedule_loop():
    last_minute = None
    now = datetime.now()
    current_minute = now.strftime('%H:%M')
    if current_minute != last_minute:
        check_schedules()
        last_minute = current_minute
    _time.sleep(30)
    continue
