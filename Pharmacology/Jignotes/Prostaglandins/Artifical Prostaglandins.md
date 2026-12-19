---
status: pending
tags: []
subject: Pharmacology
topic: Prostaglandins
up: 145
---

# Artifical Prostaglandins

### Artificial Prostaglandins (Prostaglandin Analogues)

#### PGE1 Analogues

**1. [[Misoprostol]]**
*   **Mechanism:** Synthetic PGE1 analogue that increases gastric mucus and bicarbonate secretion and inhibits gastric acid secretion.
*   **Clinical Uses:**
    *   Prevention and healing of NSAID-induced gastric ulcer.
    *   Medical abortion.
    *   Cervical priming and induction of labor.
*   **Adverse Effects:** [[Acute Diarrhoeal Diseases|Diarrhea]], abdominal cramps, and uterine bleeding. It is contraindicated during pregnancy due to the risk of fetal distress and [[abortion]].

**2. Alprostadil**
*   **Mechanism:** Synthetic PGE1 that acts as a potent vasodilator.
*   **Clinical Uses:**
    *   **Neonatology:** Used to maintain a [[patent ductus arteriosus]] in neonates with congenital heart defects until surgery can be performed.
    *   **Urology:** Used for the treatment of [[erectile dysfunction]].

#### PGE2 Analogues

**1. Dinoprostone**
*   **Mechanism:** Synthetic PGE2 that strongly stimulates the contraction of the myometrium and promotes cervical ripening.
*   **Clinical Uses:**
    *   Cervical priming (ripening) prior to labor induction.
    *   Induction of mid-trimester abortion.

#### PGF2a Analogues

**1. Carboprost (15-methyl PGF2a)**
*   **Mechanism:** Synthetic derivative of PGF2a that produces intense myometrial contractions.
*   **Clinical Uses:**
    *   Management of [[postpartum hemorrhage]].
    *   Induction of abortion.

**2. Ophthalmic Prostaglandin Analogues (Latanoprost, Bimatoprost, Travoprost, Unoprostone)**
*   **Mechanism:** Topical PGF2a analogues that decrease intraocular pressure by increasing the uveoscleral outflow of [[aqueous humor]].
*   **Clinical Uses:**
    *   Treatment of open-angle glaucoma.
*   **Adverse Effects:** Can cause irreversible brown pigmentation of the iris and increased growth of eyelashes.

#### PGI2 Analogues (Prostacyclin Analogues)

**1. Epoprostenol, Iloprost, Treprostinil**
*   **Mechanism:** Synthetic analogues of [[prostacyclin]] (PGI2) that act as powerful vasodilators and potent inhibitors of [[Platelets|platelet aggregation]].
*   **Clinical Uses:**
    *   Treatment of [[pulmonary arterial hypertension]] to reduce pulmonary vascular resistance.
    *   Epoprostenol is occasionally used to prevent platelet aggregation during extracorporeal circulation like hemodialysis or meningococcal sepsis.

---

### Summary Table of Artificial Prostaglandins

| Prostaglandin Class | Drug Name | Primary Clinical Uses |
| :--- | :--- | :--- |
| **PGE1 Analogues** | Misoprostol | NSAID-induced ulcer prevention, Medical abortion, Cervical priming |
| | Alprostadil | Patent ductus arteriosus, Erectile dysfunction |
| **PGE2 Analogues** | Dinoprostone | Cervical ripening, Labor induction, Abortion |
| **PGF2a Analogues** | Carboprost | Postpartum hemorrhage, Abortion |
| | Latanoprost, Bimatoprost, Travoprost | Open-angle glaucoma |
| **PGI2 Analogues** | Epoprostenol, Iloprost, Treprostinil | Pulmonary arterial hypertension |

> [!warning] Diagram Alert
> Flowchart detailing the classification of synthetic prostaglandin analogues based on their parent molecule (PGE1, PGE2, PGF2a, PGI2) branching out to respective drugs and their primary organ system targets (GI, Uterus, Eye, Blood vessels).

### Mnemonics

**Mnemonic for Misoprostol Uses: "MAC"**
*   **M**edical abortion
*   **A**cid-peptic disease (NSAID-induced ulcers)
*   **C**ervical ripening

**Mnemonic for Glaucoma Prostaglandin Analogues: "Let Blindness Terminate"**
*   **L**atanoprost
*   **B**imatoprost
*   **T**ravoprost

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
