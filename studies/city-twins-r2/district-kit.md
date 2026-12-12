# District operating kit • printable facilitator copy

The exercise concerns a simulated service. A resident can use a printed work order or ask a facilitator to record a correction without a phone, account or personal identifier. Keep an anonymous case ID and the dated scenario. Read the public outcome back to the participant before closing the session.

## بطاقة ورشة الحي

اختر المدينة والخيار ويوم الخدمة. سجّل معرّف الحالة والكمية المستلمة والمتبقية. إذا تأخر الدفع، ابحث عن تاريخ المراجعة والدفعة الأولى والدفعة الأخيرة. يمكن إبداء اعتراض على ورقة أو عبر الميسّر. سجّل سبب الاعتراض ومصدر المعلومة التي قد تغيّر القرار. هذه الأمثلة محاكاة، ولا تمنح حقاً فعلياً في التعاقد أو الحصول على دفعة.

| السؤال | المسؤول في التمرين | ما يُسلَّم للمشارك |
|---|---|---|
| متى تصل خدمة الجمع؟ | مشرف التوزيع | اليوم والمنطقة والحمولة الممكنة والكمية المنتظرة |
| أين ذهبت المواد؟ | مشغّل موقع الاستلام | سجل الرحلة والوزن ووجهة الاسترداد أو التخلص |
| لماذا تأخر الدفع؟ | المراجع المالي | حالة الفاتورة والمبلغ المحجوز وأيام المراجعة والتسوية |
| كيف يُصحّح السجل؟ | ميسّر الشكاوى ثم محرّر النموذج | رقم الاعتراض والرد ومصدر التصحيح وإصدار المقارنة الجديد |

## Walk through a successful job and a dispute

Choose Baghdad → Rehabilitate → Closure, outage and funding cut. Use the day control or open [the invoice file](results/baghdad-rehabilitate-disrupted/invoices.csv.gz).

| Simulated case | What happens | What to check |
|---|---|---|
| Service day 190 | Posted on day 190 and settled on day 198. | Match the invoice ID with the payment entry and accepted tonnes. |
| Service day 192 | The undisputed share settles on day 200. The remaining claim settles on day 217 after simulated review. | Sum both payments and compare with the invoice amount. Review is a simulated decision rule. |
| Service day 194 | The operator issues a paper record during the outage. The same ID posts on day 196, and payment arrives on day 204. | Check event history, posting date and absence of duplicate payment. |

One hundred minor units equal one scenario currency unit in the cash ledger. This is an accounting convention for the model. Only aggregate shift hours and wages are modeled. Evaluating an individual worker’s eligibility, take-home pay or appeal rights needs the local programme rules.

## Roles, assets and sample agreements

| Role | Commitment to record before the simulated start | Handoff |
|---|---|---|
| Resident or assisted-service desk | Origin, service request, allowed materials, access needs and contact route of choice | Anonymous reference for a collection or a complaint |
| Dispatcher | Truck, shift, payload, mapped journey, receiving window and backup destination | Work order and revised estimate if the site closes |
| Crew | Hours worked, location status, quantity collected and issue to raise | Delivery record and wage statement |
| Receiver | Record accepted load, rejection, quality grade, and closure reason | Custody record for the operator and finance |
| Merchant | Count refill units, customer deposits, returns, breakage, labour, rent and replacement | Goods, cash and deposit balances reconciled daily |
| Inspector and finance team | Separate commercial acceptance and cash settlement, record partial payment and review outcome | Traceable invoice, payment and outstanding amount |
| Workshop | Identify revision, tooling, qualified staff, inspection slot, parts and repair window | Accepted or rejected unit and maintenance obligation |
| Operator/editor | Name the support contact, response window and escalation path for the exercise | Published correction and preserved superseded run |

**One shop day.** Use one row of [merchant stock](results/merchants.csv) with the matching cash entries. Check that stock on hand plus containers outstanding plus cumulative damaged units equals initial stock plus replacements. Calculate trading margin from refill sales less wholesale cost, handling wages, rent and replacement. Deposits are refundable liabilities. The default store occupies an assumed 16 m² and begins with 2,400 containers. The buyer and merchant can change deposit size, breakage and collection arrangements when adapting the kit. The sample design assumes fixed return timing; sustained customer loss and inventory theft still require their own assumptions.

**A local materials exchange.** The simulated operator supplies saleable dry material to a buyer after contamination and wash constraints. The exchange record should identify grade, accepted quantity, scale or measurement method, price, buyer, seller, travel responsibility, water demand and what happens during interruption. Price and buyer identity in the model are hypothetical. A zero-water or zero-price counterfactual provides a practical test of commercial exposure.

**A supplier quotation.** Record the project and drawing revision, quantity, material origin, available machine hours, trained staff, acceptance tests, reject and rework terms, packaging, delivery dates, price date, payment schedule, repair rights, spares and after-sales obligations. The [package assumptions](configs/factory.json) and [monthly inspection ledger](results/supplier-months.csv) give a numerical example. The rail owner retains engineering acceptance.

## Exercise and challenge form

| Field | Entry |
|---|---|
| City, edition, scenario ID, date and output field | |
| Participant role and preferred channel, without personal details | |
| Task attempted, first action and whether assistance was required | |
| Result in the participant’s own words, including units | |
| Main uncertainty, unfavorable effect or source to check | |
| Proposed correction and evidence date | |
| Responsible reviewer, next response date and escalation contact | |
| Outcome and revised publication ID | |

Ask a resident for the next action after a closure; a journalist to reproduce a headline; a planner to change one operating input; a finance officer to find unpaid claims; a supplier to find a constrained capability; and a researcher to rerun the release. Record completion, elapsed time, handoff delay and unresolved questions. The edition includes automated checks for these paths. No participant response is prefilled or inferred.

## Adapt the kit

Local partners supply their geography, asset condition, material grades, costs, working practices, support contacts, agreements and appropriate review. Reuse the workflow, schema, test cases and publication machinery. Begin with an existing service and compare maintaining it, repairing it and expanding it under the same conditions. If a simulation is proposed for implementation, record the accountable institution, procurement authority, staffing, recurrent funding, land access, maintenance, independent acceptance and evaluation design before making delivery commitments.

