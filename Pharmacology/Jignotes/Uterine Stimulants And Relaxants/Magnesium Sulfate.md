---
status: pending
tags: []
subject: Pharmacology
topic: Uterine Stimulants And Relaxants
up: 329
---

# Magnesium Sulfate

### Overview of Magnesium Sulfate as a Uterine Relaxant

Magnesium sulfate is a highly versatile and critical pharmacological agent widely used in obstetrics. It primarily acts as a tocolytic agent (uterine relaxant) and a central nervous system depressant. It is especially valuable in managing pregnancy-induced complications where other classical [[tocolytics]] might be contraindicated.

---

### Mechanism of Action

The physiological and pharmacological effects of magnesium sulfate depend on its ability to modulate neuromuscular transmission and depress excitable tissues:
*   **Neuromuscular Blockade:** It depresses neuromuscular transmission by inhibiting the release of [[acetylcholine]] from presynaptic nerve terminals and antagonizing its depolarizing activity at the motor end plate.
*   **Smooth Muscle Relaxation:** It exerts a direct depressant action on uterine smooth muscle, reducing both the frequency and intensity of uterine contractions.
*   **CNS and Cardiac Depression:** It acts as a CNS depressant and mildly depresses the myocardium while causing peripheral vasodilation (leading to [[Postural Hypotension|hypotension]] and flushing).

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of magnesium sulfate at the neuromuscular junction and its systemic effects on the uterus, cns, and heart

---

### Obstetric Indications

Magnesium sulfate is a cornerstone drug in maternal-fetal medicine, primarily indicated for two major conditions:

| Therapeutic Indication | Rationale for Use |
| :--- | :--- |
| **Preterm Labour** | Acts as a tocolytic to relax the [[uterus]] and halt premature uterine contractions. It is the preferred alternative when beta-2 agonists (like terbutaline or salbutamol) are contraindicated, such as in pregnant women with [[diabetes mellitus]] or heart disease. |
| **[[Pre-eclampsia]] and [[Eclampsia]]** | Used primarily as an anticonvulsant to suppress and prevent convulsions (seizures). It additionally helps to control [[blood pressure]] in toxaemia of pregnancy due to its mild vasodilatory properties. |

---

### Dosage and Administration

Due to its narrow therapeutic index, magnesium sulfate must be administered carefully, usually via the intravenous route with strict monitoring.
*   **Loading Dose:** A bolus dose of 2 g is infused over 10–20 minutes.
*   **Maintenance Dose:** Followed by a 1 g/litre intravenous infusion.

---

### Adverse Effects and Toxicity Progression

High doses of magnesium sulfate can cause significant depression of multiple organ systems. Continuous monitoring of the patient's reflexes, respiratory rate, and cardiac status is mandatory. 

#### Systemic Adverse Effects
*   **Cardiovascular:** Hypotension, [[cardiac arrhythmias]], and [[hypothermia]].
*   **Neurological:** CNS depression and generalized muscle weakness.

#### Progressive Magnesium Toxicity
Toxicity follows a predictable, concentration-dependent clinical pattern:

| Toxicity Stage | Clinical Manifestation | Target System Affected |
| :---: | :--- | :--- |
| **Early** | Loss of patellar reflex (deep tendon reflexes) | Neuromuscular junction |
| **Intermediate** | Respiratory depression | Brainstem respiratory centers |
| **Late / Severe** | Cardiac arrhythmias leading to [[cardiac arrest]] | Myocardium and cardiac conduction system |

> **Mnemonic for Magnesium Sulfate Toxicity:**
> Remember the sequence with **PRA**:
> *   **P** - **P**atellar reflex loss (First sign to appear)
> *   **R** - **R**espiratory depression (Follows reflex loss)
> *   **A** - **A**rrest of the heart (Final fatal stage)

---

### Drug Interactions and Contraindications

*   **Contraindications:** It should not be used in patients with [[myasthenia gravis]], as it will dangerously exacerbate skeletal muscle weakness by further inhibiting acetylcholine release.
*   **Drug Interactions:** Magnesium sulfate strongly potentiates the effects of both depolarizing and competitive neuromuscular blockers (e.g., succinylcholine, pancuronium). Doses of these muscle relaxants must be carefully adjusted if the patient is already receiving magnesium therapy.

---

### Non-Obstetric Uses (Brief Overview)

While prominent in obstetrics, magnesium sulfate also has diverse applications across other medical fields:
1.  **Gastrointestinal:** Used orally as an osmotic purgative and an antacid.
2.  **Neurological:** Administered rectally to reduce raised intracranial tension.
3.  **Cardiovascular:** Used parenterally to treat specific cardiac arrhythmias (e.g., following [[Myocardial Infarction)|myocardial infarction]]).
4.  **Topical:** Applied as a poultice (with glycerin) to relieve local oedema and [[inflammation]] via osmotic mechanisms.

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
