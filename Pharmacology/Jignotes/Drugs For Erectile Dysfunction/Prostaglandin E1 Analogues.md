---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Erectile Dysfunction
up: 294
---

# Prostaglandin E1 Analogues

### Prostaglandin E1 Analogues in Erectile Dysfunction

Alprostadil is the primary synthetic Prostaglandin E1 analogue utilized in the management of [[Erectile Dysfunction]]. 

#### Routes of Administration
Because it cannot be given orally for this indication, Alprostadil relies on localized delivery methods:
*   **Intracavernosal Injection:** Directly injected into the Corpora cavernosa of the penis. It is frequently combined with other vasodilators to enhance clinical efficacy.
*   **Transurethral Suppository:** Inserted directly into the urethra as a needle-free alternative to injection. 

#### Pharmacological Effects and Clinical Utility
*   **Duration of Action:** A single administration of Alprostadil typically produces a rigid erection lasting **1 to 2 hours**.
*   **Place in Therapy:** Although highly effective, Alprostadil is generally considered a second-line or alternative option. Oral Phosphodiesterase-5 inhibitors (e.g., Sildenafil, Tadalafil) are overwhelmingly preferred as first-line therapy due to their non-invasive route, ease of use, and favorable safety profile.

> [!warning] Diagram Alert
> flowchart showing the routes of administration of alprostadil and its local mechanism of action in the corpora cavernosa

#### Adverse Effects and Complications
The localized application of Prostaglandin E1 analogues carries specific, notable risks:
*   **[[Priapism]]:** A dangerous, prolonged, and painful erection. This is a medical emergency that requires immediate intervention to prevent permanent tissue damage and penile fibrosis.
*   **Local Pain and Irritation:** Injection site pain or urethral burning can occur depending on the route of administration.

#### Management of Alprostadil-Induced Priapism
If Priapism occurs, emergency management dictates a stepwise approach:
1.  **Aspiration:** Physical removal of trapped blood from the Corpora cavernosa using a needle and syringe.
2.  **Vasoconstrictor Injection:** Cautious intracavernosal administration of a vasoconstrictor, such as [[Vasopressor Agents#Phenylephrine|Phenylephrine]], to counteract the vasodilation and promote detumescence.

#### Summary Table: Alprostadil Characteristics

| Feature | Description |
| :--- | :--- |
| **Drug Class** | Prostaglandin E1 analogue |
| **Primary Indication** | Erectile Dysfunction |
| **Delivery Routes** | Intracavernosal injection, Transurethral suppository |
| **Duration of Erection** | 1 to 2 hours |
| **Major Adverse Effect** | Priapism |
| **Emergency Reversal** | Aspiration + Phenylephrine |

> **Mnemonic to Remember Alprostadil:**
> **AL-PROST-A-DIL**
> **AL**l **PROST**aglandins **A**re **DIL**ators (produces localized penile vasodilation to facilitate an erection).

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
