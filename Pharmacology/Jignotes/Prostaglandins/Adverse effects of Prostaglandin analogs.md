---
status: pending
tags: []
subject: Pharmacology
topic: Prostaglandins
up: 148
---

### Adverse Effects of Prostaglandin Analogs

Prostaglandin analogs are synthetically derived medications that mimic the action of endogenous prostaglandins. Because [[prostaglandin receptors]] are widely distributed throughout the body, these drugs have systemic effects that often present as predictable, mechanism-based adverse reactions. 

#### 1. Gastrointestinal and Obstetric Analogs
**Drugs:** [[Misoprostol]] (PGE1), Dinoprostone (PGE2), Carboprost (PGF2α)
*   **Gastrointestinal Effects:** 
    *   [[Acute Diarrhoeal Diseases|Diarrhea]] is the most common dose-limiting side effect (especially with Misoprostol). 
    *   Abdominal cramps, nausea, and vomiting.
    *   Rarely, rectal ulcer and gastric bezoars can occur.
*   **Obstetric/Gynecological Effects:**
    *   Uterine hyperstimulation or [[uterine rupture]] (when used for cervical ripening or labor induction).
    *   Unintended [[abortion]] (contraindicated in pregnancy unless used specifically for medical termination).
*   **Systemic Effects:** 
    *   [[Fever]] and chills (very common with Dinoprostone and Carboprost).
    *   Bronchospasm: Highly significant with Carboprost (contraindicated in patients with [[bronchial asthma]]).

#### 2. Ophthalmic Analogs (PGF2α Derivatives)
**Drugs:** Latanoprost, Bimatoprost, Travoprost (used for [[open angle glaucoma]])
*   **Ocular Effects:**
    *   **Iris pigmentation:** Irreversible browning of the iris due to increased melanin content in melanocytes.
    *   **Eyelash hypertrichosis:** Increased length, thickness, and number of eyelashes (sometimes used therapeutically for cosmetic purposes).
    *   Conjunctival hyperemia (bloodshot eyes).
    *   Ocular irritation, stinging, and foreign body sensation.
    *   Deepening of the superior sulcus (periorbital fat atrophy).
    *   [[Cystoid macular edema]] (especially in aphakic patients) and exacerbation of [[Anterior Uveitis|uveitis]].

#### 3. Pulmonary Hypertension Analogs (PGI2 / Prostacyclin Analogs)
**Drugs:** Epoprostenol, Iloprost, Treprostinil, Beraprost
*   **Cardiovascular Effects:** 
    *   Severe flushing and headache due to profound vasodilation.
    *   Hypotension and reflex [[tachycardia]].
*   **Musculoskeletal & Systemic Effects:**
    *   Jaw pain (especially with Epoprostenol infusion).
    *   Myalgia and arthralgia.
    *   Diarrhea and nausea.
    *   Increased risk of bleeding due to inhibition of [[Platelets|platelet aggregation]].

#### 4. Urological and Neonatal Analogs
**Drugs:** Alprostadil (PGE1)
*   **In [[Erectile dysfunction]] (Intracavernosal/Urethral administration):**
    *   Penile pain and burning sensation.
    *   [[Priapism]] (prolonged, painful erection requiring medical emergency intervention).
    *   Penile fibrosis with repeated injections.
*   **In Neonates (to maintain a [[patent ductus arteriosus]]):**
    *   Apnea (respiratory depression).
    *   [[Bradycardia]] and hypotension.
    *   Fever and cortical proliferation of long bones (with prolonged infusion).

---

### Summary Table of Adverse Effects

| Analog Class | Drug Examples | Primary Indication | Characteristic Adverse Effects |
| :--- | :--- | :--- | :--- |
| **PGE1** | Misoprostol | NSAID-induced gastric ulcer, Abortion | Diarrhea, Abdominal cramps, Gastric bezoars, Uterine contractions |
| **PGE1** | Alprostadil | Erectile dysfunction, Patent ductus arteriosus | Penile pain, Priapism, neonatal apnea |
| **PGE2** | Dinoprostone | Cervical ripening | Fever, Vomiting, Uterine hyperstimulation |
| **PGF2α** | Carboprost | [[Postpartum hemorrhage]] (PPH) | Bronchospasm, Severe diarrhea, Fever |
| **PGF2α** | Latanoprost, Bimatoprost | Open angle glaucoma | Brown iris pigmentation, Eyelash hypertrichosis, Conjunctival hyperemia |
| **PGI2** | Epoprostenol, Iloprost | [[Pulmonary hypertension]] | Flushing, Headache, Jaw pain, Hypotension |

---

> [!warning] Diagram Alert
> Flowchart categorizing prostaglandin analogs by their receptor classes (PGE1, PGE2, PGF2a, PGI2) branching into their specific target organs and corresponding major adverse effects.

### High-Yield Mnemonics

**Mnemonic for Latanoprost/Bimatoprost (PGF2α) Side Effects:**
Remember **"PGF"** for **PGF**2α analogs:
*   **P** - **P**igmentation of the iris (brown)
*   **G** - **G**rowth of eyelashes (hypertrichosis)
*   **F** - **F**lushing of the eye (Conjunctival hyperemia)

**Mnemonic for General Systemic Prostaglandin Side Effects:**
Prostaglandins can **HURT**:
*   **H** - **H**eadache & Hypotension (Vasodilation)
*   **U** - **U**terine cramps
*   **R** - **R**edness (Flushing)
*   **T** - **T**ummy aches (Diarrhea, Abdominal cramps)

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
