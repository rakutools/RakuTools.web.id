#!/usr/bin/env python3
"""Shared operation engine for RakuTools CLI utilities 36-100.
RakuTools — https://rakutools.web.id
"""
import base64,codecs,collections,colorsys,csv,datetime,email.utils,hashlib,html,ipaddress,json,math,mimetypes,re,secrets,socket,string,unicodedata,uuid,xml.etree.ElementTree as ET
from urllib.parse import quote,unquote,urlsplit,parse_qsl,urlencode
def run_tool(op,value):
    if op=="hex_encode": out=value.encode().hex()
    elif op=="hex_decode": out=bytes.fromhex(value).decode()
    elif op=="binary_encode": out=" ".join(format(b,"08b") for b in value.encode())
    elif op=="binary_decode": out=bytes(int(x,2) for x in value.split()).decode()
    elif op=="rot13": out=codecs.encode(value,"rot_13")
    elif op=="caesar": out="".join(chr((ord(c)-65+3)%26+65) if c.isupper() else chr((ord(c)-97+3)%26+97) if c.islower() else c for c in value)
    elif op=="slugify": out=re.sub(r"-+","-",re.sub(r"[^a-z0-9]+","-",unicodedata.normalize("NFKD",value).encode("ascii","ignore").decode().lower())).strip("-")
    elif op=="text_upper": out=value.upper()
    elif op=="text_lower": out=value.lower()
    elif op=="text_title": out=value.title()
    elif op=="text_reverse": out=value[::-1]
    elif op=="text_stats": out=f"Characters: {len(value)} | Words: {len(value.split())} | Lines: {len(value.splitlines())} | UTF-8 bytes: {len(value.encode())}"
    elif op=="word_frequency": out="\n".join(f"{w}: {n}" for w,n in collections.Counter(re.findall(r"[\w'-]+",value.lower())).most_common(20))
    elif op=="char_frequency": out="\n".join(f"{repr(c)}: {n}" for c,n in collections.Counter(value).most_common(30))
    elif op=="line_dedupe": out="\n".join(dict.fromkeys(value.splitlines()))
    elif op=="line_sort": out="\n".join(sorted(value.splitlines(),key=str.casefold))
    elif op=="line_number": out="\n".join(f"{i:>4} | {line}" for i,line in enumerate(value.splitlines(),1))
    elif op=="trim_lines": out="\n".join(x.strip() for x in value.splitlines())
    elif op=="blank_remove": out="\n".join(x for x in value.splitlines() if x.strip())
    elif op=="base64_encode": out=base64.b64encode(value.encode()).decode()
    elif op=="base64_decode": out=base64.b64decode(value,validate=True).decode()
    elif op=="url_encode": out=quote(value,safe="")
    elif op=="url_decode": out=unquote(value)
    elif op=="html_encode": out=html.escape(value,quote=True)
    elif op=="html_decode": out=html.unescape(value)
    elif op=="json_pretty": out=json.dumps(json.loads(value),indent=2,ensure_ascii=False)
    elif op=="json_minify": out=json.dumps(json.loads(value),separators=(",",":"),ensure_ascii=False)
    elif op=="json_validate": out="Valid JSON. Top-level type: "+type(json.loads(value)).__name__
    elif op=="json_sort": out=json.dumps(json.loads(value),sort_keys=True,indent=2,ensure_ascii=False)
    elif op=="jwt_decode":
        p=value.split(".")
        if len(p)!=3: raise ValueError("Expected three JWT segments")
        dec=lambda x: json.dumps(json.loads(base64.urlsafe_b64decode(x+"="*((4-len(x)%4)%4))),indent=2)
        out="HEADER\n"+dec(p[0])+"\nPAYLOAD\n"+dec(p[1])+"\nWARNING: signature not verified."
    elif op=="regex_check": re.compile(value); out="Regular expression compiles successfully."
    elif op=="email_extract": out="\n".join(sorted(set(re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",value))))
    elif op=="url_extract": out="\n".join(sorted(set(re.findall(r"https?://[^\s<>]+",value))))
    elif op=="ip_validate":
        ip=ipaddress.ip_address(value); out=f"Valid IPv{ip.version}\nPrivate: {ip.is_private}\nGlobal: {ip.is_global}\nLoopback: {ip.is_loopback}\nMulticast: {ip.is_multicast}"
    elif op=="cidr_info":
        n=ipaddress.ip_network(value,strict=False); out=f"Network: {n}\nVersion: IPv{n.version}\nPrefix: /{n.prefixlen}\nAddresses: {n.num_addresses}\nFirst: {n.network_address}\nLast: {n[-1]}"
    elif op=="dns_resolve": out="\n".join(sorted(set(x[4][0] for x in socket.getaddrinfo(value,None))))
    elif op=="reverse_dns": out=socket.gethostbyaddr(str(ipaddress.ip_address(value)))[0]
    elif op=="url_inspect":
        u=urlsplit(value); out=f"Scheme: {u.scheme}\nHostname: {u.hostname}\nPort: {u.port}\nPath: {u.path}\nQuery: {u.query}\nFragment: {u.fragment}"
    elif op=="http_status":
        codes={"200":"OK: success","201":"Created","301":"Moved Permanently","302":"Found","400":"Bad Request","401":"Unauthorized","403":"Forbidden","404":"Not Found","405":"Method Not Allowed","408":"Request Timeout","409":"Conflict","410":"Gone","413":"Content Too Large","429":"Too Many Requests","500":"Internal Server Error","502":"Bad Gateway","503":"Service Unavailable","504":"Gateway Timeout"}; out=codes.get(value,"No built-in explanation for this status.")
    elif op=="hex_color":
        h=value.lstrip("#")
        if not re.fullmatch(r"[0-9a-fA-F]{6}",h): raise ValueError("Expected six HEX digits")
        r,g,b=(int(h[i:i+2],16) for i in (0,2,4)); hh,ll,ss=colorsys.rgb_to_hls(r/255,g/255,b/255); out=f"RGB: {r}, {g}, {b}\nHSL: {round(hh*360)}, {round(ss*100)}%, {round(ll*100)}%"
    elif op=="iso_date": out=datetime.datetime.fromisoformat(value).isoformat()
    elif op=="timestamp_date": out=datetime.datetime.fromtimestamp(float(value),datetime.timezone.utc).isoformat()
    elif op=="text_entropy":
        c=collections.Counter(value); n=len(value); e=-sum((v/n)*math.log2(v/n) for v in c.values()) if n else 0; out=f"Shannon entropy: {e:.4f} bits/character"
    elif op=="unicode_info": out="\n".join(f"{c!r} U+{ord(c):04X} {unicodedata.name(c,'UNKNOWN')}" for c in value)
    elif op=="ascii_codes": out=" ".join(f"{ord(c)}(0x{ord(c):X})" for c in value)
    elif op=="number_base":
        n=int(value,0); out=f"Binary: {bin(n)}\nOctal: {oct(n)}\nDecimal: {n}\nHex: {hex(n)}"
    elif op=="secure_token": out=secrets.token_urlsafe(max(16,min(int(value or "32"),128)))
    elif op=="uuid_gen": out=str(uuid.uuid4())
    elif op=="random_int":
        a,b=(int(x) for x in value.split("|",1))
        if a>b: raise ValueError("Minimum exceeds maximum")
        out=str(secrets.randbelow(b-a+1)+a)
    elif op=="password_score":
        c=sum(bool(set(chars)&set(value)) for chars in (string.ascii_lowercase,string.ascii_uppercase,string.digits,string.punctuation)); score=min(4,int(len(value)>=8)+int(len(value)>=12)+int(len(value)>=16)+int(c>=3)); out=f"Length: {len(value)}\nCharacter classes: {c}\nHeuristic score: {score}/4\nNot a breach check or guarantee."
    elif op=="hmac_sha256":
        import hmac
        k,m=value.split("|",1); out=hmac.new(k.encode(),m.encode(),hashlib.sha256).hexdigest()
    elif op=="sha256_text": out=hashlib.sha256(value.encode()).hexdigest()
    elif op=="sha512_text": out=hashlib.sha512(value.encode()).hexdigest()
    elif op=="sha3_text": out=hashlib.sha3_256(value.encode()).hexdigest()
    elif op=="md5_text": out=hashlib.md5(value.encode()).hexdigest()+" (legacy checksum only; not collision resistant)"
    elif op=="url_query": out="\n".join(f"{k} = {v}" for k,v in parse_qsl(value.lstrip("?"),keep_blank_values=True))
    elif op=="query_build": out=urlencode([tuple(x.split("=",1)) for x in value.splitlines() if "=" in x])
    elif op=="mime_guess":
        t,e=mimetypes.guess_type(value); out=f"MIME: {t or 'Unknown'}\nEncoding: {e or 'None'}"
    elif op=="http_date": out=email.utils.parsedate_to_datetime(value).astimezone(datetime.timezone.utc).isoformat()
    elif op=="csv_inspect":
        rows=list(csv.reader(value.splitlines())); out=f"Rows: {len(rows)}\nColumns in first row: {len(rows[0]) if rows else 0}\nHeader: {rows[0] if rows else []}"
    elif op=="xml_validate":
        root=ET.fromstring(value); out=f"Well-formed XML. Root: {root.tag}; direct children: {len(root)}"
    elif op=="ini_inspect":
        import configparser
        c=configparser.ConfigParser(); c.read_string(value); out="\n".join("["+s+"]\n"+"\n".join(f"{k}={v}" for k,v in c.items(s)) for s in c.sections())
    elif op=="password_policy":
        checks={"length >= 12":len(value)>=12,"lowercase":any(x.islower() for x in value),"uppercase":any(x.isupper() for x in value),"digit":any(x.isdigit() for x in value),"symbol":any(x in string.punctuation for x in value)}; out="\n".join(("PASS " if ok else "FAIL ")+k for k,ok in checks.items())
    elif op=="csp_template": out="default-src 'self'; object-src 'none'; base-uri 'self'; frame-ancestors 'self'; upgrade-insecure-requests"
    elif op=="security_headers": out="\n".join(["X-Content-Type-Options: nosniff","Referrer-Policy: strict-origin-when-cross-origin","Content-Security-Policy: default-src 'self'; object-src 'none'; base-uri 'self'","Permissions-Policy: camera=(), microphone=(), geolocation=()","Strict-Transport-Security: max-age=31536000; includeSubDomains"])
    elif op=="html_entity_count":
        count=len(re.findall(r"&(?:[A-Za-z]+|#d+|#x[0-9A-Fa-f]+);",value)); out=f"Entities found: {count}"
    else: raise ValueError("Unknown operation: "+op)
    print(out)
    return 0
