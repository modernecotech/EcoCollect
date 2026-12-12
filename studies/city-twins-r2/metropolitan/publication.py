"""Publish accessible Arabic and English views of the same replay outputs."""
from html import escape
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LABELS = {
    "reference": ("الخدمة المرجعية", "Reference collection"),
    "recovery": ("تحسين الاسترداد", "Improve recovery"),
    "metro_8y": ("الاسترداد والقطار في ٨ سنوات", "Recovery and eight-year rail build"),
    "metro_12y": ("الاسترداد والقطار في ١٢ سنة", "Recovery and twelve-year rail build"),
}
DISTRICTS = dict(zip("green-zone-airport karkh-centre maamil kadhimiya rusafa-centre adhamiyah bob-al-sham ghadeer karrada shaab sadr-2 new-baghdad dora sadr-1 mansour shula rashid".split(),
    "الخضراء والمطار|مركز الكرخ|المعامل|الكاظمية|مركز الرصافة|الأعظمية|بوب الشام|الغدير|الكرادة|الشعب|الصدر الثانية|بغداد الجديدة|الدورة|الصدر الأولى|المنصور|الشعلة|الرشيد".split("|")))


def bi(ar, en):
    return f'<span lang="ar">{escape(str(ar))}</span><span lang="en">{escape(str(en))}</span>'


def grid(headers, rows):
    return '<div class="scroll"><table><thead><tr>' + ''.join('<th scope="col">'+h+'</th>' for h in headers) + '</tr></thead><tbody>' + ''.join('<tr>'+''.join('<td>'+str(v)+'</td>' for v in row)+'</tr>' for row in rows) + '</tbody></table></div>'


def map_view(gis):
    lines = [f for f in gis["features"] if f["properties"]["kind"] == "line"]
    xy = [p for f in lines for p in f["geometry"]["coordinates"]]
    xmin, xmax = min(p[0] for p in xy), max(p[0] for p in xy)
    ymin, ymax = min(p[1] for p in xy), max(p[1] for p in xy)
    scale = min(640/((xmax-xmin)*math.cos(math.radians((ymin+ymax)/2))),405/(ymax-ymin))
    def point(p):
        return (15+(p[0]-xmin)*scale*math.cos(math.radians((ymin+ymax)/2)),15+(ymax-p[1])*scale)
    drawing = []
    for layer in ("roads","water"):
        context=json.loads((ROOT/f"inputs/baghdad-{layer}.geojson").read_bytes())
        for feature in context["features"]:
            geom=feature["geometry"]
            coords=geom["coordinates"]
            paths={"LineString":[coords],"MultiLineString":coords,"Polygon":coords}
            if geom["type"]=="MultiPolygon":
                parts=[ring for polygon in coords for ring in polygon]
            else:
                parts=paths.get(geom["type"],[])
            for part in parts:
                pixels=[]
                for coord in part:
                    pos=point(coord)
                    if not pixels or math.dist(pos,pixels[-1])>1:
                        pixels.append(pos)
                if len(pixels)<2:
                    continue
                points=" ".join("%.1f,%.1f"%pt for pt in pixels)
                colour="#98c6ce" if layer=="water" else "#cdd5cb"
                drawing.append(f'<polyline points="{points}" fill="none" stroke="{colour}" stroke-width=".85"/>')
    for f in lines:
        pts = " ".join("%.1f,%.1f" % point(p) for p in f["geometry"]["coordinates"])
        props = f["properties"]
        drawing.append(f'<polyline points="{pts}" fill="none" stroke="{props["stroke"]}" stroke-width="3"><title>{props["line_id"]}</title></polyline>')
    for f in gis["features"]:
        if f["properties"]["kind"] == "interchange":
            x,y = point(f["geometry"]["coordinates"])
            drawing.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.5" fill="white" stroke="#162f36"/>')
    return '<svg viewBox="0 0 670 435" role="img" aria-label="شبكة قطارات بغداد المقترحة / Proposed Baghdad railway">'+''.join(drawing)+'</svg>'


def render(out,cfg,rail,gis,data,result,daily,annual,districts,refs):
    a = cfg["assumptions"]
    sections = []
    nav = []
    def section(anchor, title, content):
        label = bi(*title)
        nav.append('<a href="#'+anchor+'">'+label+'</a>')
        sections.append('<section id="'+anchor+'"><h2>'+label+'</h2>'+content+'</section>')
    def para(ar,en):
        return '<p>'+bi(ar,en)+'</p>'
    def link(path,ar,en):
        return '<a href="'+escape(path,quote=True)+'">'+bi(ar,en)+'</a>'
    def label(name):
        return bi(*LABELS.get(name,(name,name)))
    s = rail["summary"]
    reach = rail["named_suburban_journeys"]["origins"]
    lines = rail["cost"]["service"]["rolling_stock_lines"]
    section("city",("استكشف بغداد","Explore Baghdad"),
        para(f"يقيس المخطط وصول السكان سيراً لمسافة ١٫٣ كم إلى مواقع المحطات. تختلف النسبة حسب خريطة السكان: {s['worldpop_1300_pct']:.2f}% في WorldPop و{s['ghsl_1300_pct']:.2f}% في GHSL. التغطية أضعف من مخطط الحلقتين.",
             f"Within a 1.3 km street walk of a proposed station, the study places {s['worldpop_1300_pct']:.2f}% of residents using WorldPop and {s['ghsl_1300_pct']:.2f}% using GHSL. The earlier two-ring layout reaches more residents.")+
        '<div class="panels"><figure>'+map_view(gis)+'<figcaption>'+bi("المسارات الثمانية والتقاطعات المقترحة. الشمال إلى الأعلى.","All eight proposed services and their interchanges. North is up.")+
        ' · OpenSourceRail · © OpenStreetMap contributors · Natural Earth · Protomaps</figcaption></figure>'+
        grid([bi("المسار","Service"),bi("كم","km"),bi("قطارات عاملة مفترضة","Working sets")],[(k,f'{v["route_km"]:.2f}',v["active_trainsets"]) for k,v in lines.items()])+'</div>'+
        grid([bi("منطقة المنشأ","Origin"),bi("السير إلى المسار، متر","Walk to route, m"),bi("وجهات مباشرة","Direct destinations"),bi("وجهات بتبديلين أو أقل","Within two transfers")],
          [(bi({"Basmaya":"بسماية","Nahrawan":"النهروان","Tajiyat":"التاجيات"}.get(k,k),k),f'{v["walk_m"]:,.0f}',v["direct_through_destination_count"],v["destination_count_by_max_transfers"]["2"]) for k,v in reach.items()])+
        para("نتائج الوصول تخص الوجهات المختبرة في الخطة. تحتاج مدة الرحلة الفعلية والأسعار والإتاحة للأشخاص ذوي الإعاقة إلى أدلة إضافية.","Access refers to the destinations tested in the railway study. Actual travel times, fares and step-free access require separate evidence."))
    opts=result["options"]
    threshold=result["recovery_cash_break_even_sale_usd_t"]
    rows=[(label(k),v["first_full_service_year"] or "—",f'{v["peak_public_cash_usd"]/1e6:,.1f}',v["years_over_budget"],f'{v["net_public_cash_pv_usd"]/1e9:,.3f}') for k,v in opts.items()]
    section("compare",("قارن خيارات الاستثمار","Compare investments"),
        para(f"تبلغ الميزانية المفترضة {a['annual_budget_usd']/1e9:g} مليار دولار سنوياً. يتوزع البناء بالتساوي ثم تفتح الشبكة كاملة. تظهر الفجوات كالتزامات تحتاج إلى تمويل.",
             f"Test a hypothetical annual public envelope of ${a['annual_budget_usd']/1e9:g}bn. Construction draws are spread evenly and the whole railway opens together. A gap flags financing still to find.")+
        grid([bi("الخيار","Option"),bi("سنة التشغيل المفترضة","Assumed opening"),bi("ذروة النقد العام، مليون دولار","Peak public cash, $m"),bi("سنوات تجاوز الميزانية","Years over budget"),bi("القيمة الحالية للنقد، مليار دولار","Cash PV, $bn")],rows)+
        (para(f"يتساوى خيار الاسترداد والخدمة المرجعية نقدياً عند سعر بيع {threshold:.2f} دولار للطن المسترد مع ثبات الكميات. أدخل سعراً آخر لمعرفة الفرق.",
              f"Recovery and reference collection have equal discounted public cash requirements at a sale price of ${threshold:.2f} per recovered tonne, holding volumes fixed. Test another price.")+
         '<label>'+bi("سعر البيع، دولار للطن","Selling price, USD/tonne")+' <input id="price" type="number" min="0" step="0.5" value="'+str(a["recovery_sale_usd_t"])+'"></label> <output aria-live="polite" id="difference"></output>' if threshold is not None else '')+
        para("المقارنة مالية. لا تثمّن زمن السفر أو التهجير أو أثر الخدمات على الأسر. تظل الالتزامات غير المسددة في دفتر السنوات.",
             "This compares cash requirements. Travel time, displacement and household service gains remain unpriced. Outstanding provider claims remain visible in the annual ledger."))
    year=a["disruption_year"]
    area_rows=[r for r in districts if r["option"]=="recovery"]
    section("year",("تابع سنة في بغداد","Follow a year in Baghdad"),
        para(f"أُعيد توزيع الكميات المعلنة لعام ٢٠٢٥ على أيام سنة {year}. اختبر إغلاقاً لسبعة أيام وانقطاعاً رقمياً ليومين. يحتفظ المشغّل بالسجلات ثم يرحّل الفواتير عند عودة الخدمة.",
             f"For {year}, the model spreads reported 2025 collection tonnage across the calendar. A seven-day receiving closure coincides with a two-day records outage. Queues carry forward and offline invoices post when the service returns.")+
        '<label>'+bi("اليوم","Date")+f' <input type="date" id="day" value="{year}-07-13" min="{year}-01-01" max="{year}-12-31"></label><div id="events" aria-live="polite"></div>'+
        '<details><summary>'+bi("النتائج حسب المنطقة في خيار الاسترداد","Recovery results by reporting area")+'</summary>'+
        grid([bi("المنطقة","Reporting area"),bi("جمع معلن ٢٠٢٥، طن","2025 reported tonnes"),bi("استرداد محاكى، طن","Simulated recovered tonnes"),bi("الانتظار، طن × يوم","Queue, tonne-days")],
            [(bi(DISTRICTS.get(r["district"],r["district"]),r["district"]),f'{r["reported_2025_t"]:,}',f'{r["recovered_t"]:,.0f}',f'{r["backlog_tonne_days"]:,.0f}') for r in area_rows])+'</details>'+
        para("تعكس فروق المناطق أحجام الجمع المنشورة. مواقع المنشآت ومسارات الشاحنات وأسعار المواد لم تُقَس في هذه الدراسة.","District differences reflect published collection volumes. Facility locations, truck routes and sale prices remain unmeasured in this study."))
    base=rail["cost"]["cost_cases"]["base"]
    family=rail["beam_schedule"]["by_family"]["curved_ugirder"]
    selected=next((r for r in annual if r["construction"]),None)
    extra=""
    if selected:
        extra=para(f"في أول سنة بناء يخصص المثال {selected['allocated_local_package_hours']:,.0f} ساعة للفنيين المحليين و{selected['external_package_hours']:,.0f} ساعة للتوريد الخارجي. تؤخذ ساعات صيانة آليات الجمع من طاقة الورشة أولاً.",
                 f"In the first construction year the example assigns {selected['allocated_local_package_hours']:,.0f} hours of a support package locally and {selected['external_package_hours']:,.0f} hours externally. Collection-fleet maintenance gets first call on workshop capacity.")
    section("economy",("تتبّع المال والعمل المحلي","Trace money and local work"),
        para(f"تقدير القطار الأساسي {base['installed_planning_usd_m']/1000:.2f} مليار دولار للإنشاء و{base['annual_operations_total_usd_m']:.1f} مليون دولار للتشغيل السنوي بأسعار ٢٠٢٦. تتضمن الحسابات تجديدات بعد ١٥ و٢٠ و٢٥ سنة تشغيلية.",
             f"The base railway study allows ${base['installed_planning_usd_m']/1000:.2f}bn for installation and ${base['annual_operations_total_usd_m']:.1f}m per operating year in 2026 prices. The accounts include scheduled renewals in operating years 15, 20 and 25.")+
        para(f"للمصنع المحلي مثال محدد: {family['girders']:,} عارضة منحنية تحتاج إلى {family['girder_concrete_m3']:,.0f} متر مكعب من الخرسانة وفق حصر الدراسة. القوالب والفحوص وحقوق إصلاح المعدات وسعة الورشة عناصر تحتاج إلى تسعير واعتماد.",
             f"A supplier can inspect a specific planning quantity: {family['girders']:,} curved girders requiring {family['girder_concrete_m3']:,.0f} m³ of concrete. Moulds, inspection, repair rights and actual workshop capacity need supplier evidence.")+
        extra+para("أجور الطواقم جزء من تكلفة المشغّل. أجرة الراكب مدفوع من الأسرة وإيراد للمشغّل. يعرض الدفتر هذه التدفقات مرة واحدة عند حساب حاجة الموازنة.",
                   "Crew wages are a component of operator cost. Fares paid by households are received by the operator. The public cash calculation deducts that receipt once.")+
        para("تحتفظ الخدمة الرقمية بنسخ من سجلات الجمع. تتغير كلفة الكهرباء مع عدد الفواتير وعبء التجهيز، وتدخل كلفة الدعم والاستبدال في حساب الموازنة. تظهر طاقة الجر للقطار في عمود مستقل.",
             "The records service stores copies of collection invoices. Its electricity calculation includes idle power and processing per invoice. The public budget also covers support and equipment replacement. Railway traction energy has its own account.")+
        link("annual.csv","تنزيل الحساب السنوي الكامل","Download all annual accounts"))
    official=json.loads((ROOT/"inputs/official-survey.json").read_bytes())["reporting_areas"][0]
    links=[("annual.csv","الحسابات السنوية","Annual accounts"),("districts.csv","المناطق","Districts"),("disrupted-year.csv","اليوميات","Daily events"),("comparison.json","نتائج المقارنة","Comparison JSON"),("run-receipt.json","بصمات التشغيل","Execution hashes"),("scenario.json","الافتراضات","Editable assumptions"),("../sources.json","سجل المصادر","Source register"),("../inputs/rail.geojson","الخريطة","Network GeoJSON"),("../README.md","المنهج وإعادة التشغيل","Methods and replay")]
    links.append(("sensitivity.csv","جدول الحساسية","Sensitivity grid"))
    section("evidence",("افحص الأدلة","Inspect the evidence"),
        para(f"جمع ١٧ صفاً من تقرير الأمانة يعطي {sum(data['waste']['district_t'].values()):,} طناً لعام ٢٠٢٥. يورد المسح الوطني {float(official['annual_collected_tonnes']):,.1f} طناً للأمانة. تحتاج حدود التغطية ومنهج القياس إلى مطابقة قبل تفسير الفرق.",
             f"Seventeen entries in the Mayoralty series sum to {sum(data['waste']['district_t'].values()):,} tonnes for 2025. A national municipal survey gives {float(official['annual_collected_tonnes']):,.1f} tonnes for the Mayoralty. Coverage and measurement need reconciliation before interpreting the difference.")+
        para("بيانات الجمع والحرارة مرجع تاريخي. المسارات والكلفة تقديرات منشورة، والطلب والدخل المستقبليان افتراضات محاكاة. أعيد استخدام طقس محطة المطار للأعوام اللاحقة. لا توجد مقارنة مستقلة مع سجل تشغيلي يومي للمدينة.",
             "Collection and temperature series describe an earlier year. Railway geometry and prices come from a planning study. Future demand and income use assumptions. Airport weather repeats annually. Independent citywide daily operations have yet to validate these results.")+
        '<p>'+link(refs['rail.json']['url'],"دراسة السكك","Railway study")+' · '+link(data["waste"]["url"],"تقرير الأمانة، ص٩","Mayoralty report, printed p. 9")+' · '+link(data["weather"]["gsod_url"],"بيانات الطقس","GSOD weather")+'</p>'+
        '<div class="files">'+' '.join(link(*l) for l in links)+'</div>'+
        para("لتصحيح رقم، سجّل معرّف السيناريو واسم الحقل والمصدر البديل، ثم أعد تشغيل المقارنة واحفظ الإصدار السابق. يحتاج النشر للاستخدام العام إلى مراجعة محلية للغة والافتراضات.",
             "To challenge a figure, record its scenario ID, field and proposed source, rerun the comparison and preserve the earlier version. Local language and methodological review remain open."))
    data_js = {"labels":{k:LABELS.get(k,[k,k]) for k in opts},"delta":(opts.get("recovery",{}).get("recovered_pv_t",0)-opts.get("reference",{}).get("recovered_pv_t",0)), "threshold":threshold,
        "days":{k:{r["date"]:[r["accepted_t"],r["closing_queue_t"],r["offline_invoices"]] for r in daily if r["option"]==k} for k in ("reference","recovery") if k in opts}}
    html = """<!doctype html><html lang="ar" dir="rtl"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>مختبر بغداد | Baghdad city study</title><style>
*{box-sizing:border-box}body{margin:0;background:#faf9f4;color:#172e33;font:17px/1.65 system-ui,sans-serif}main,header,nav{max-width:1030px;margin:auto;padding:1rem 1.5rem}header{border-bottom:3px solid #196858}h1{font-size:clamp(2rem,5vw,3.6rem);line-height:1.2;margin:.25em 0}h2{font-size:1.8rem;margin:.1em 0;color:#134b47}p{max-width:85ch}button,input{font:inherit;padding:.25em .55em}button{cursor:pointer}nav,.files{display:flex;flex-wrap:wrap;gap:1em}a{color:#055851;text-underline-offset:.22em}section{padding:1.6rem 0;border-top:1px solid #c6d4cf;scroll-margin-top:1em}.panels{display:grid;grid-template-columns:3fr 2fr;gap:1em;align-items:center}figure{margin:0}svg{width:100%;height:auto;background:#eef2eb}figcaption,small{font-size:.85rem}.scroll{overflow:auto}table{border-collapse:collapse;width:100%;font-variant-numeric:tabular-nums}td,th{padding:.45em .6em;text-align:start;border-bottom:1px solid #cfdbd6}th{background:#e8eee8}summary{cursor:pointer;padding:1em 0}html[lang=ar] span[lang=en],html[lang=en] span[lang=ar]{display:none}.actions{display:flex;gap:.6em;justify-content:end}output{display:block;font-weight:650}a:focus-visible,button:focus-visible,input:focus-visible{outline:3px solid #986400}@media(max-width:680px){.panels{display:block}body{font-size:16px}}@media print{body{background:white;font-size:11pt}nav,.actions,input,.files{display:none}section{break-before:auto}.scroll{overflow:visible}tr,figure{break-inside:avoid}}</style>"""
    html += '<header><div class="actions"><button id="lang" type="button">English</button><button onclick="window.print()">'+bi("طباعة","Print")+'</button></div><small>'+bi("دراسة محاكاة • بغداد • كانون الأول ٢٠٢٦","Simulation study • Baghdad • December 2026")+'</small><h1>'+bi("كيف يمكن تحسين خدمات بغداد؟","What could improve Baghdad’s services?")+'</h1>'+para("استكشف خطة القطار وخدمات الجمع. تتبّع ما تحتاجه المدينة من مال وطاقة وعمل، وغيّر الافتراضات لترى متى تتغير النتيجة.","Explore the proposed railway and collection services. Trace the money, energy and work each option needs, then test what would change the result.")+'</header><nav>'+''.join(nav)+'</nav><main>'+''.join(sections)+'<small>'+escape(cfg["id"])+'</small></main>'
    html += '<script id="model" type="application/json">'+json.dumps(data_js,ensure_ascii=False).replace("<","\\u003c")+'</script>'+"""
<script>
const model=JSON.parse(document.getElementById('model').textContent);
const by=id=>document.getElementById(id);
function update(){
 const ar=document.documentElement.lang==='ar', fmt=new Intl.NumberFormat(ar?'ar-IQ':'en',{maximumFractionDigits:1});
 const price=by('price');
 if(price){const diff=(model.threshold-price.valueAsNumber)*model.delta/1e6;
 by('difference').textContent=Number.isFinite(diff)?(ar?'فرق الحاجة إلى النقد العام للاسترداد مقارنة بالمرجع، مليون دولار: ':'Recovery minus reference public cash requirement, USD million: ')+fmt.format(diff):'';}
 by('events').replaceChildren();
 for(const [key,dates] of Object.entries(model.days)){
 const row=dates[by('day').value]; if(!row)continue;
 const p=document.createElement('p'); p.textContent=model.labels[key][ar?0:1]+' • '+fmt.format(row[0])+(ar?' طن مقبول، ':' t accepted, ')+fmt.format(row[1])+(ar?' طن في الانتظار، ':' t queued, ')+fmt.format(row[2])+(ar?' فاتورة غير متصلة':' offline invoices');by('events').append(p);}
}
by('lang').onclick=()=>{const ar=document.documentElement.lang==='en';document.documentElement.lang=ar?'ar':'en';document.documentElement.dir=ar?'rtl':'ltr';by('lang').textContent=ar?'English':'العربية';update();};
by('day').oninput=update;if(by('price'))by('price').oninput=update;update();</script></html>"""
    (out/"index.html").write_text(html)

