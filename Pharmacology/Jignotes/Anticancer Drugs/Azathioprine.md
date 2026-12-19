---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1261
---

# Azathioprine

**Overview & Mechanism of Action**
* **Azathioprine** is a potent immunosuppressant and anticancer drug primarily acting as an antimetabolite.
* **Prodrug Conversion:** It is a prodrug that undergoes conversion in the body to its active metabolite, **[[6-mercaptopurine]]**.
* **Mechanism:** The drug directly inhibits [[DNA Replication|DNA synthesis]], thereby preventing cellular proliferation. This mechanism is particularly effective at halting the rapid division of [[lymphocytes]] involved in immune responses. 

**Pharmacokinetics & Pharmacogenetics**
* **Metabolic Pathways:** After conversion to 6-mercaptopurine, the drug relies on highly specific enzymatic pathways for degradation and inactivation:
  1. **Thiopurine methyl-transferase (TPMT)**.
  2. **Xanthine oxidase**.
* **Clinical Pharmacogenetics:** Patients who possess genetic polymorphisms resulting in decreased TPMT activity are at a severely increased risk of accumulating the drug, leading to life-threatening drug toxicity or treatment failure. Assessment of TPMT levels is clinically advised before initiating therapy.

> [!warning] Diagram Alert
> Flowchart showing the conversion of Azathioprine to 6-mercaptopurine and its subsequent degradation pathways highlighting the roles of TPMT and Xanthine Oxidase

**Clinical Indications**
* **[[Organ Transplantation]]:** Widely utilized to prevent [[Keratoplasty#Graft Rejection|graft rejection]] in transplant recipients.
* **[[Autoimmune Diseases]]:** Increasingly used as a disease-modifying agent in various nonmalignant immune-mediated conditions.

**Adverse Effects**
* **Bone Marrow Suppression:** The most prominent dose-limiting toxicity, which can manifest as profound [[leukopenia]], [[Drug Induced Thrombocytopenia\|thrombocytopenia]], and [[Definition and Classification of Anemia|anemia]]. 
* **[[Megaloblastic Anemia]]:** As a consequence of direct inhibition of DNA synthesis and subsequent [[Folic Acid|folate deficiency]], red blood cell maturation is impaired, resulting in enlarged erythrocytes.
* **Hepatotoxicity:** Liver damage is a notable side effect requiring monitoring of [[liver function tests]].
* **Gastrointestinal Issues:** Associated with the induction or exacerbation of [[peptic ulcer disease]].

**Important Drug Interactions**

| Co-administered Drug Class/Agent | Mechanism & Clinical Consequence |
| :--- | :--- |
| **Xanthine Oxidase Inhibitors** (e.g., Febuxostat) | Inhibit the degradation of 6-mercaptopurine. This leads to massive drug accumulation and severe drug toxicity. *Concurrent use is heavily contraindicated*. |
| **Neuromuscular Blocking Agents** | Azathioprine interacts with both competitive and depolarizing neuromuscular blockers (e.g., succinylcholine), potentially altering the magnitude or duration of neuromuscular blockade during surgery. |
| **Myelosuppressive Agents & ACE Inhibitors** | Coadministration vastly increases the risk of severe leukopenia, thrombocytopenia, and anemia due to compounded effects on the bone marrow. |
| **[[Mycophenolate Mofetil]]** | Both agents strongly inhibit lymphocyte proliferation pathways; they should **not** be used in combination for [[immunosuppression]]. |
| **Tofacitinib** | Combining these drugs is contraindicated as it may lead to overwhelming and dangerous immunosuppression. |

**Mnemonic for Azathioprine**
To easily recall the core pharmacological traits of Azathioprine, remember **"AZA"**:
* **A** – **Anemia** (Megaloblastic anemia) and **Autoimmune diseases**
* **Z** – **Zero** Xanthine oxidase inhibitors allowed (avoids fatal toxicity)
* **A** – **Assess** TPMT enzyme levels before starting therapy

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
