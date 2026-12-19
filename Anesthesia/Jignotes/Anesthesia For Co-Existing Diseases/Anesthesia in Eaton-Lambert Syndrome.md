---
status: pending
tags: []
subject: Anesthesia
topic: Anesthesia For Co-Existing Diseases
up: 186
---

# Anesthesia in Eaton-Lambert Syndrome

# Anesthesia in Eaton-Lambert Syndrome (Lambert-Eaton Myasthenic Syndrome)

### Pathophysiology & Clinical Presentation
Eaton-Lambert Syndrome, also known as Lambert-Eaton Myasthenic Syndrome (LEMS), is a rare autoimmune disorder of neuromuscular transmission. 

*   **The Core Defect:** The body produces autoantibodies directed against **presynaptic voltage-gated calcium channels** at the motor nerve terminal. This prevents the normal influx of calcium into the nerve terminal, resulting in a markedly reduced quantal release of the neurotransmitter acetylcholine (ACh) at the motor end plate.
*   **Paraneoplastic Association:** LEMS is most commonly a paraneoplastic syndrome associated with **small cell carcinoma of the lung**. The cancer cells express identical voltage-gated calcium channels, which triggers the initial autoimmune cross-reaction. It can also occur, less commonly, as an idiopathic autoimmune disease.
*   **Clinical Signs:**
    *   **Proximal Muscle Weakness:** Typically begins in the lower extremities and may progressively spread to involve the upper limbs, bulbar muscles, and respiratory muscles.
    *   **The Warm-Up Phenomenon:** In stark contrast to Myasthenia Gravis, muscle weakness in LEMS actually **improves with repeated effort** (exercise). As the nerve is repeatedly stimulated, calcium accumulates in the presynaptic terminal, forcing more ACh to be released.
    *   **Autonomic Dysfunction:** Manifestations such as dry mouth, male impotence, and orthostatic hypotension are very common.

### Medical Management
Unlike Myasthenia Gravis, LEMS patients respond less dramatically to traditional anticholinesterase drugs. Primary medical therapy includes:
*   **3,4-diaminopyridine (3,4-DAP)** and **Guanidine hydrochloride**: These agents work by increasing the presynaptic release of acetylcholine, producing significant clinical improvement.
*   **Immunomodulation:** Corticosteroids, immunosuppressive medications, or plasmapheresis may be utilized to decrease the autoantibody load.

---

### Anesthetic Management

**Preoperative Considerations**
*   **Avoid Respiratory Depressants:** Patients with LEMS frequently exhibit marked overall debility. Premedication with benzodiazepines, opioids, and other medications with sedative effects must be administered with extreme caution, or completely avoided, due to the high risk of prolonged respiratory depression.

**Intraoperative Management**
*   **Extreme Sensitivity to Muscle Relaxants:** This is the most critical anesthetic concept for LEMS. Patients are **exquisitely sensitive to BOTH depolarizing (succinylcholine) AND nondepolarizing neuromuscular blocking agents (NMBs)**. 
*   **Volatile Anesthetics:** Potent inhalational (volatile) anesthetic agents alone are often completely sufficient to provide adequate muscle relaxation for both intubation and the surgical procedure. 
*   **Dosing NMBs:** If muscle relaxants are absolutely necessary, they should be given in very small, carefully titrated increments.
*   **Mandatory Monitoring:** Quantitative neuromuscular monitoring (using a peripheral nerve stimulator) is strictly mandatory throughout the procedure. 

**Reversal of Neuromuscular Blockade**
*   Because of the presynaptic nature of the disease, standard reversal with neostigmine alone may be insufficient. Successful reversal of neuromuscular blockade in LEMS often requires a combination of an **anticholinesterase** AND **4-aminopyridine** to ensure adequate presynaptic acetylcholine release.

---

### Easy to Remember Mnemonic: LEMS

To easily recall the most highly tested concepts of this disease, remember the acronym **LEMS**:

*   **L** - **L**ung cancer associated (Small Cell Lung Carcinoma is the most common trigger).
*   **E** - **E**xercise improves the weakness (The "warm-up" effect).
*   **M** - **M**uscle relaxants are dangerous (Extremely sensitive to BOTH depolarizing and nondepolarizing NMBs).
*   **S** - pre**S**ynaptic voltage-gated calcium channel defect.

---

### Comparison Table: Eaton-Lambert Syndrome vs. Myasthenia Gravis
*A favorite exam topic is distinguishing these two neuromuscular junction disorders.*

Feature | Eaton-Lambert Syndrome (LEMS) | Myasthenia Gravis (MG)
--- | --- | ---
**Pathology Site** | <br> • **Presynaptic** defect <br> • Antibodies to voltage-gated Calcium channels | <br> • **Postsynaptic** defect <br> • Antibodies to Nicotinic ACh receptors
**Associated Conditions** | <br> • Small Cell Lung Carcinoma | <br> • Thymoma / Thymic hyperplasia
**Effect of Exercise** | <br> • Muscle strength **improves** with repeated effort | <br> • Muscle weakness **worsens** (fatigues) with repeated effort
**Autonomic Dysfunction** | <br> • Common (e.g., dry mouth, impotence) | <br> • Absent
**Response to Depolarizing NMBs (Succinylcholine)** | <br> • **Sensitive** | <br> • **Resistant** (requires higher doses if used)
**Response to Nondepolarizing NMBs** | <br> • **Sensitive** | <br> • **Sensitive**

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
