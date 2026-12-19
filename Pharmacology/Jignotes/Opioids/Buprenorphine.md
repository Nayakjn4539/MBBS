---
status: pending
tags: []
subject: Pharmacology
topic: Opioids
up: 548
---

# Buprenorphine

### **Classification and Overview**
Buprenorphine is a semi-synthetic, highly lipophilic opioid analgesic. It is classified as a **mixed agonist-antagonist** or **partial agonist** opioid. It is distinct from full agonists like [[morphine]] and [[methadone]] due to its unique receptor binding profile and clinical applications, primarily serving a dual role in [[analgesia]] and the management of Opioid Use Disorder (OUD).

### **Mechanism of Action**
*   **Receptor Affinity:** It acts as a partial agonist at the mu-opioid receptor ($\mu$-receptor) and an antagonist at the kappa-opioid receptor ($\kappa$-receptor).
*   **Binding Characteristics:** It has a very high affinity for the $\mu$-receptor but low intrinsic activity. It binds tightly and dissociates very slowly (half-life of dissociation is approximately 170 minutes, compared to 7 minutes for [[fentanyl]]). 
*   **Ceiling Effect:** Because it is a partial agonist, buprenorphine exhibits a therapeutic "ceiling effect." Increasing the dose beyond a certain point (typically 50-100 mg equivalent) does not produce a corresponding increase in analgesia or respiratory depression.

> [!warning] Diagram Alert
> mechanism of action showing partial agonism at the mu-opioid receptor and the ceiling effect on respiratory depression compared to full agonists

### **Pharmacokinetics**
*   **Absorption & Administration:** 
    *   Due to extensive first-pass metabolism, it has poor oral bioavailability and is typically not administered via the conventional oral route.
    *   Formulations include sublingual tablets, transmucosal films, transdermal patch, subcutaneous implant, intramuscular (IM), and intravenous (IV) injections.
    *   Peak blood concentrations occur within 5 minutes for IM injection and 1 to 2 hours for sublingual administration.
*   **Distribution:** Highly bound to plasma proteins and lipophilic, allowing it to remain in tissues for several days. 
*   **Metabolism:** Extensively metabolized in the liver primarily by the CYP3A4 isoenzyme to its active metabolite, norbuprenorphine. 
*   **Excretion:** It has a long terminal elimination half-life (~40 hours). Most of the drug is excreted unchanged in the feces, with a smaller portion (and conjugated metabolites) eliminated in the urine.

### **Clinical Uses and Dosages**

| Indication | Clinical Notes | Typical Dosages |
| :--- | :--- | :--- |
| **Moderate-to-Severe Pain** | Effective for acute and chronic pain (e.g., cancer pain). 0.3 mg IM is roughly equianalgesic to 10 mg IM morphine. | **IM/IV/SC:** 0.3–0.6 mg <br> **Sublingual:** 0.2–0.4 mg 6–8 hourly |
| **Opioid Use Disorder** (Detoxification & Maintenance) | Provides prolonged suppression of opioid withdrawal and blocks the euphoric effects of other opioids due to high receptor affinity. Approved for office-based treatment. | **Induction:** 2–4 mg/day <br> **Maintenance:** 12–16 mg/day (sublingual/transmucosal) |

*Note: For OUD, buprenorphine is frequently formulated in a fixed-dose combination with [[naloxone]] (e.g., Suboxone). Naloxone has very poor sublingual bioavailability (1-3%) and remains inactive when taken correctly. However, if the tablet/film is dissolved and injected intravenously, the naloxone antagonizes the receptors and prevents the "high," thereby deterring IV misuse.*

### **Adverse Effects & Toxicity**
*   **Precipitated Withdrawal:** If administered to a patient currently physically dependent on full $\mu$-agonists (like [[heroin]] or methadone), its high affinity and partial agonism will competitively displace the full agonist, instantly precipitating a severe opioid withdrawal syndrome. *Patients must be in mild-to-moderate withdrawal before initiating therapy.*
*   **Respiratory Depression:** While the ceiling effect makes it safer than full agonists, respiratory depression can still occur. If it does, it is notably difficult to reverse with standard doses of naloxone due to the slow dissociation of buprenorphine from the receptors.
*   **Cardiovascular:** Potential for QTc prolongation (baseline ECG recommended in at-risk patients).
*   **Common Opioid Effects:** Nausea, vomiting, dizziness, [[sedation]], and a decrease in blood pressure.

### **Drug Interactions**
*   **CYP3A4 Inhibitors and Inducers:** Co-administration with CYP3A4 inhibitors (e.g., macrolides, azole antifungals, HIV protease inhibitors) increases plasma levels, while inducers (e.g., [[rifampin]], certain [[anticonvulsants]]) decrease efficacy.
*   **CNS Depressants:** Fatal interactions can occur when combined with other central nervous system depressants, especially [[benzodiazepines]] or alcohol, which amplify the risk of severe respiratory depression and somnolence.

### **Mnemonic for Buprenorphine Pharmacology**
Remember the word **BUP**:
*   **B** – **Binds** tightly (high affinity, slow dissociation).
*   **U** – **Unique** ceiling effect (due to partial $\mu$-agonism, safer overdose profile).
*   **P** – **Precipitates** withdrawal (if given prematurely to someone dependent on full agonists).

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
