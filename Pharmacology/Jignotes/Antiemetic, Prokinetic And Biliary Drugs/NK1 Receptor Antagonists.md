---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 815
---

# NK1 Receptor Antagonists

### Neurokinin 1 (NK1) Receptor Antagonists

> [!warning] Diagram Alert
> flow chart depicting the mechanism of action of NK1 receptor antagonists blocking substance P in the chemoreceptor trigger zone and the vomiting center

#### **Mechanism of Action**
*   **Target Site:** These drugs act primarily in the area postrema (which houses the chemoreceptor trigger zone or CTZ) and the nucleus tractus solitarius (NTS) in the medulla oblongata.
*   **Receptor Blockade:** They competitively bind to and block the neurokinin 1 (NK1) receptors in these central areas.
*   **Ligand Inhibition:** By blocking the receptors, they prevent the binding of substance P, a naturally occurring neuropeptide that is highly emetogenic and acts as the primary endogenous ligand for the NK1 receptor.
*   **Result:** Complete blockade of central vomiting signals triggered by circulating cytotoxic drugs or emetogenic toxins. 

#### **Pharmacological Agents**
There are two primary drugs in this class used in clinical practice:
1.  **[[Aprepitant]]:** The prototype oral formulation.
2.  **[[Fosaprepitant]]:** A water-soluble intravenous prodrug that is rapidly converted into Aprepitant within the body.

| Feature | Aprepitant | Fosaprepitant |
| :--- | :--- | :--- |
| **Route of Administration** | Oral | Intravenous (IV) |
| **Drug Type** | Active drug | Prodrug |
| **Onset of Action** | Relatively quick | Rapid (due to IV administration) |
| **Clinical Setting** | Outpatient / Home therapy | Hospital / Day-care chemotherapy |

#### **Pharmacokinetics**
*   **Half-life (t1/2):** Approximately 12 hours, allowing for convenient once-daily dosing.
*   **Metabolism:** Extensively metabolized in the liver by the cytochrome P450 enzyme system, predominantly by the CYP3A4 isoenzyme.
*   **Drug Interactions:** Because they are metabolized by and act as moderate inhibitors of CYP3A4, they can compete with and elevate the plasma concentrations of other co-administered drugs metabolized by the same pathway.

#### **Therapeutic Uses**
NK1 receptor antagonists are not typically used as monotherapy. They are most efficacious when used as part of a multi-drug antiemetic regimen to prevent chemotherapy-induced nausea and vomiting (CINV), especially for highly emetogenic anticancer drugs (like [[cisplatin]]). 

**Standard Triple Antiemetic Regimen for CINV:**
1.  **NK1 Receptor Antagonist** (e.g., Aprepitant) 
2.  **5-HT3 Receptor Antagonist** (e.g., [[Ondansetron]])
3.  **Glucocorticoid** (e.g., [[Dexamethasone]])

*Note: The combined efficacy of this triple regimen is significantly greater than the use of any of these individual drugs alone.*

#### **Standard Dosage Protocol (Aprepitant)**
*   **Day 1 (Day of Chemotherapy):** 125 mg taken orally 1 hour prior to chemotherapy.
*   **Days 2 and 3:** 80 mg taken orally once daily.

#### **Adverse Effects**
The drugs in this class are generally well-tolerated and lack the central nervous system depression or autonomic side effects seen with older antiemetics. The most common side effects include:
*   **Dizziness**
*   **Weakness** / Fatigue
*   **[[Diarrhoea]]**

> **Mnemonic for NK1 Antagonists Adverse Effects:**
> **DWD** (Driving With Distraction - because you feel sick):
> **D** - Dizziness
> **W** - Weakness
> **D** - Diarrhoea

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
