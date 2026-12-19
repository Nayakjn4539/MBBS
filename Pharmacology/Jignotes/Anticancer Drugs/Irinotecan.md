---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1282
---

# Irinotecan

**Irinotecan** is a cytotoxic antineoplastic agent belonging to the class of camptothecin analogues. It is primarily utilized in the management of gastrointestinal malignancies and exerts its effects by targeting DNA replication processes.

#### Mechanism of Action
*   **Prodrug Activation:** Irinotecan is a prodrug that undergoes conversion in the liver and serum by the enzyme carboxylesterase 2 (CES2) into its highly active metabolite, SN-38.
*   **Target:** The active metabolite SN-38 is a specific topoisomerase I inhibitor.
*   **DNA Damage:** It binds to the topoisomerase I-DNA complex, stabilizing the transient cleavable complex. This prevents the religation of the cleaved DNA strand, leading to the accumulation of irreversible double-strand DNA breaks when the replication fork collides with the complex. 
*   **Cell Cycle Specificity:** Because it disrupts DNA replication, it is an S-phase specific cytotoxic drug.

#### Pharmacokinetics and Gut Microbiome Interaction
The unique metabolism of irinotecan heavily involves the gastrointestinal microbiome, which directly relates to its most prominent toxicity.

1.  **Hepatic Inactivation:** In the liver, the active SN-38 is conjugated by the enzyme uridine diphosphate glucuronosyltransferase (UGT1A1) to form the inactive SN-38 glucuronide.
2.  **Biliary Excretion:** The inactive SN-38 glucuronide is secreted into the [[bile]] and subsequently enters the large intestine.
3.  **Bacterial Reactivation:** Within the colon, resident bacteria (opportunistic flora) produce the enzyme beta-glucuronidase (β-glucuronidase). This enzyme cleaves the glucuronide moiety, reactivating the compound back into the toxic SN-38 directly within the gut lumen.
4.  **Toxicity & Recirculation:** High local intestinal levels of SN-38 damage the intestinal mucosa, and some of the drug undergoes [[Excretion of Drugs#Enterohepatic Recirculation|enterohepatic recirculation]], prolonging its half-life.

> [!warning] Diagram Alert
> Flowchart of Irinotecan metabolism showing conversion to SN-38 by CES2, inactivation by UGT1A1 to SN-38 glucuronide in the liver, excretion into bile, and reactivation in the gut by bacterial beta-glucuronidases

#### Therapeutic Uses
*   **[[Colorectal cancer]]:** It is a cornerstone drug for the treatment of advanced and metastatic [[colorectal carcinoma]].
*   **FOLFIRINOX Regimen:** Irinotecan is frequently combined with folinic acid, [[5-fluorouracil]] (5-FU), and [[oxaliplatin]] to treat advanced gastrointestinal tumors, such as pancreatic cancer and colorectal cancer.

#### Adverse Effects and Toxicity
The toxicity profile of irinotecan is severe and requires meticulous clinical management. 

*   **Myelosuppression:** Primarily presents as severe [[neutropenia]], increasing the risk of life-threatening infections.
*   **Nausea and Vomiting:** Commonly induces severe emesis, requiring robust antiemetic prophylaxis.
*   **[[Acute Diarrhoeal Diseases|Diarrhea]]:** The dose-limiting toxicity of irinotecan. It manifests in two distinct clinical phases (see table below).

| Feature | Acute Diarrhea | Delayed Diarrhea |
| :--- | :--- | :--- |
| **Onset** | Occurs during or within 24 hours of infusion | Occurs >24 hours after infusion |
| **Mechanism** | Acetylcholinesterase inhibition leading to a cholinergic syndrome | Mucosal damage by bacterial reactivation to SN-38 via beta-glucuronidase |
| **Accompanying Symptoms** | Sweating, salivation, lacrimation, [[bradycardia]], visual disturbances | Life-threatening dehydration, electrolyte imbalance, severe abdominal cramping |
| **Treatment** | [[Atropine]] (anticholinergic) | [[Loperamide]] (high-dose); experimental use of [[ciprofloxacin]] to inhibit bacterial enzymes |

> **Mnemonic:** 
> **I-run-to-the-can** = **Irinotecan** 
> *Reminds you of its most notorious side effect: severe, explosive diarrhea!*

#### Pharmacogenomics
Genetic testing is a critical component of irinotecan therapy.
*   **UGT1A1 Polymorphism:** Patients who are homozygous for the *UGT1A1\*28* allele (which causes Gilbert syndrome) have significantly reduced activity of the uridine diphosphate glucuronosyltransferase enzyme.
*   **Clinical Consequence:** These patients cannot efficiently glucuronidate and clear SN-38. This leads to an accumulation of the active metabolite, dramatically increasing the risk of profound neutropenia and lethal diarrhea. Dose reductions are absolutely required in these individuals.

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
