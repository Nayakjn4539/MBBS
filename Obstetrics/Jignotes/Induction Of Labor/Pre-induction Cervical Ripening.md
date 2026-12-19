---
status: pending
tags: []
subject: Obstetrics
topic: Induction Of Labor
up: 252
---

# Pre-induction Cervical Ripening

### Pre-Induction Cervical Assessment

Before initiating the induction of labor, the status of the cervix must be evaluated to determine its readiness. A "favorable" or "ripe" cervix is soft, effaced, and slightly dilated, allowing for successful induction. If the cervix is "unfavorable" or "unripe," pre-induction cervical ripening is strictly required to soften, efface, and dilate the cervix prior to utilizing uterotonic agents like [[oxytocin]]. 

#### Bishop's Scoring System
The [[Surgical Methods of Induction of Labour|Bishop score]] is the most reliable objective parameter to assess cervical favorability. 

**Mnemonic to remember the parameters:**
*Delhi Police Employed Special Commanders*
*   **D** – Dilatation
*   **P** – Position
*   **E** – Effacement
*   **S** – Station
*   **C** – Consistency

**Table: Modified Bishop's Pre-Induction Cervical Scoring System**
| Parameters | Score 0 | Score 1 | Score 2 | Score 3 |
| :--- | :--- | :--- | :--- | :--- |
| **Dilatation (cm)** | Closed | 1–2 | 3–4 | 5+ |
| **Effacement (%)** | 0–30 | 40–50 | 60–70 | ≥ 80 |
| **Cervical length (cm)*** | > 4 | 2–4 | 1–2 | < 1 |
| **Consistency** | Firm | Medium | Soft | – |
| **Position** | Posterior | Midline | Anterior | – |
| **Station of Head** | –3 | –2 | –1, 0 | +1, +2 |

*(Note: The modified system often replaces effacement percentage with cervical length in centimeters).*

**Interpretation of the Bishop score:**
*   **Maximum Score:** 13.
*   **Favorable Score:** 6–13 (Induction is highly likely to be successful; direct induction via amniotomy and/or oxytocin can be performed).
*   **Unfavorable Score:** 0–5 (Requires pre-induction cervical ripening).

> [!warning] Diagram Alert
> Flowchart outlining the management algorithm for induction of labor based on Bishop score assessment, branching into cervical ripening techniques versus direct amniotomy/oxytocin administration

---

### Pharmacological Methods of Cervical Ripening

#### [[Prostaglandins]] (PGs)
Prostaglandins are the most widely used agents for cervical ripening. They cause the breakdown of the cervical proteoglycan ground substance, scatter collagen fibers, and increase hyaluronic acid levels, resulting in a soft and pliable cervix.

*   **Dinoprostone (Prostaglandin E2 / PGE2):**
    *   Considered the gold standard for cervical ripening.
    *   **Forms available:** Intracervical gel (0.5 mg), intravaginal gel (1–2 mg), and intravaginal insert (10 mg).
    *   **Mechanism & Dosage:** The intravaginal insert slowly releases approximately 0.3 mg/hr of the active drug over a 12-hour period.
    *   **Benefits:** Lower side-effect profile when used locally. 

*   **[[Misoprostol]] (Prostaglandin E1 / PGE1):**
    *   Safe, highly effective, and inexpensive off-label option for cervical ripening.
    *   **Dosage & Administration:** Available as 25 µg, 50 µg, or 100 µg tablets. Can be given via the vaginal route (25–50 µg placed in the posterior fornix every 3–4 hours, maximum 6 doses) or oral route (50–100 µg every 4 hours). 
    *   **Adverse effects:** Higher incidence of uterine tachysystole and uterine hyperstimulation compared to PGE2.
    *   **Absolute Contraindication:** Women with a previous [[cesarean section]] scar or [[Myomectomy#Myomectomy|myomectomy]] scar, due to a significantly increased risk of [[uterine rupture]].

#### Other Pharmacological Agents
*   **Progesterone receptor antagonists:** [[Corticosteroid Antagonists#Mifepristone|Mifepristone]] (RU 486) can be used to promote cervical ripening by antagonizing progesterone.
*   **Oxytocin:** Though an excellent uterotonic, it is less effective as a primary cervical ripening agent compared to prostaglandins.
*   **Additional agents:** [[Relaxin]], [[hyaluronic acid]], and [[estrogen]].

---

### Mechanical and Non-Pharmacological Methods

Mechanical methods promote cervical ripening by exerting direct physical pressure on the cervix, which also secondarily stimulates the endogenous release of prostaglandins. 

*   **Transcervical balloon catheter:**
    *   A Foley catheter (usually size 16–24F) is introduced uninflated through the cervical canal past the internal os.
    *   The balloon is inflated with 30–50 mL of normal saline. 
    *   It exerts continuous downward mechanical pressure to dilate the cervix. It falls out spontaneously once the cervix reaches approximately 3–4 cm dilatation. 
*   **Extra-amniotic saline infusion (EASI):**
    *   Often combined with a balloon catheter where saline is continuously infused into the extra-amniotic space to further augment mechanical stretching and local prostaglandin release.
*   **Hygroscopic dilators / Osmotic dilators:**
    *   **Types:** Natural marine algae (Laminaria tent) or synthetic osmotic dilators.
    *   **Mechanism:** When inserted into the endocervical canal, they absorb cervical secretions and swell to 3–5 times their original diameter over 12–24 hours, inducing slow, gradual mechanical dilation. 
*   **Stripping of the membranes (Sweeping):**
    *   Involves passing the examiner's index finger through the internal cervical os and rotating it 360 degrees to separate the fetal membranes from the lower uterine segment. 
    *   This physical detachment causes localized release of endogenous prostaglandins, increasing the likelihood of spontaneous labor onset within 48 hours. 
    *   *Precautions:* May cause patient discomfort, minor vaginal bleeding, and carries a small risk of accidental amniotomy or cord prolapse.

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
