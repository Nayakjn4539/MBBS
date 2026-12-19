---
status: pending
tags: []
subject: Pharmacology
topic: Anticoagulants
up: 705
---
# Tranexamic Acid

### Tranexamic Acid (TXA)

**Overview and Drug Class**
Tranexamic acid is a potent antifibrinolytic drug and haemostatic agent used to control or prevent excessive bleeding. It is functionally similar to [[epsilon amino-caproic acid]] (EACA) but is approximately 7 times more potent.

**Mechanism of Action**
* Competitively binds to the lysine binding site on plasminogen.
* Prevents the combination of plasminogen with [[Coagulation Cascade)|fibrin]].
* Inhibits the activation of plasminogen into the active enzyme Fibrinolytics.
* *Result:* Halts the process of [[fibrinolysis]] (clot breakdown), thereby stabilizing existing blood clots and reducing bleeding.

> [!warning] Diagram Alert
> Flowchart illustrating the coagulation cascade focusing on plasminogen activation to plasmin and the inhibitory block placed by tranexamic acid at the lysine binding sites on fibrin.

**Clinical Indications**
Tranexamic acid is preferred for the prevention and control of bleeding across multiple clinical scenarios:
* **Antidote for Fibrinolytics:** Reverses life-threatening bleeding following thrombolytic drug administration (e.g., streptokinase, [[alteplase]]).
* **Surgical Bleeding:** Controls haemorrhage after [[prostatectomy]], [[tonsillectomy]], and cardiopulmonary bypass surgery.
* **Bleeding Disorders:** Used prophylactically for tooth extraction and minor surgeries in patients with mild hemophilia.
* **Gynecology:** Highly effective for menorrhagia (heavy menstrual bleeding), especially when induced by an intrauterine contraceptive device ([[Family Planning Methods|IUCD]]).
* **Trauma and Local Bleeding:** Manages recurrent epistaxis (nosebleeds), hyphema (anterior chamber eye bleed due to ocular trauma), and bleeding from a [[Peptic Ulcer Disease|peptic ulcer]].
* **Non-haemostatic Use:** Prophylactic management to prevent acute attacks in patients with hereditary angioedema.

**Mnemonic for Clinical Uses: "CLOTS"**
* **C** - Cardiopulmonary bypass surgery
* **L** - Lytic drug overdose (fibrinolytic antidote)
* **O** - Oral surgery / tooth extraction (in [[hemophilia]])
* **T** - Trauma (hyphema, epistaxis) & Tonsillectomy
* **S** - Severe menstruation (Menorrhagia)

**Dosage and Administration**
| Route | Typical Adult Dosage | Frequency |
| :--- | :--- | :--- |
| **Oral** | 10-15 mg/kg OR 1-1.5 g | 8 to 12 hourly (TDS) |
| **Intravenous (IV)** | 0.5-1.0 g | 8 hourly (via slow IV infusion) |

**Adverse Effects & Complications**
While generally safe, the inhibition of clot breakdown carries inherent risks:
* **Gastrointestinal:** Nausea and [[Epidemiology & control of acute diarrheal disease|diarrhea]] are the main and most common side effects.
* **Cardiovascular:** Increased risk of thromboembolic events due to unopposed clot stabilization. [[Thrombophlebitis]] can occur locally at the injected vein site.
* **Genitourinary:** Formation of hard clots in the urinary tract can cause ureteral obstruction, potentially leading to [[Acute renal failure|renal failure]].
* **Ocular/Neurological:** Disturbed color vision requires monitoring.
* **Immunological:** Allergic reactions can occur, though they are infrequent.


---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
