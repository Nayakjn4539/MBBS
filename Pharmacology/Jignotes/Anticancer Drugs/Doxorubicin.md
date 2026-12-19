---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1285
---


# Doxorubicin (Adriamycin)

> [!warning] Diagram Alert
> mechanism of action of doxorubicin showing dna intercalation topoisomerase II inhibition and generation of reactive oxygen species

### Overview and Class
Doxorubicin is an anthracycline antibiotic widely utilized as a potent cytotoxic anticancer drug. It is heavily relied upon in modern oncology due to its broad spectrum of activity against various malignancies, although its clinical use is strongly limited by a steep dose-response curve for significant toxicities. 

### Mechanism of Action
Doxorubicin exerts its cytotoxic effects through multiple mechanisms targeting cell replication and metabolism:
* **DNA Intercalation:** The drug directly intercalates between GC base pairs of [[DNA]], disrupting the structural integrity of the genetic material.
* **Topoisomerase Inhibition:** It acts as an inhibitor of topoisomerase II, forming a cleavable complex that prevents the resealing of DNA strands, ultimately leading to irreversible DNA double-strand breaks and cellular apoptosis.
* **Free Radical Generation:** The anthracycline structure undergoes redox cycling to produce quinone-type free radicals (reactive oxygen species). This oxidative stress damages DNA, proteins, and cell membranes. This specific mechanism is also the primary driver behind the characteristic cardiotoxicity associated with the drug.

### Clinical Indications (Therapeutic Uses)
Doxorubicin is commonly integrated into multi-drug chemotherapy regimens aimed at treating a diverse array of solid tumors and hematological malignancies:
* **[[Hodgkin Lymphoma]]:** A core component of the highly effective ABVD regimen (Adriamycin, Bleomycin, [[Vinblastine]], [[Dacarbazine]]).
* **[[Non-Hodgkin Lymphoma]]:** Used as the "H" (Hydroxydaunorubicin) in the standard CHOP regimen or CHOP-R regimen ([[Cyclophosphamide]], Hydroxydaunorubicin, Oncovin, [[Prednisolone]], and [[Rituximab]]).
* **[[Breast Carcinoma]]:** Widely used as an adjunct in metastatic and advanced breast cancer therapy.
* **Sarcomas:** Highly beneficial in the treatment of both pediatric and adult sarcomas, including [[osteogenic sarcoma]], [[Ewing sarcoma]], and soft-tissue sarcoma.

### Pharmacokinetics and Administration
* **Route:** Administered primarily via the intravenous (IV) route.
* **Formulations:** An albumin-bound or liposomal doxorubicin formulation is also available, which modifies the pharmacokinetic distribution profile and aims to mitigate certain toxicities while treating conditions like metastatic breast cancer and [[ovarian cancer]].
* **Hepatic Processing:** Requires careful dose adjustment in patients with hepatic dysfunction.

### Adverse Effects and Toxicity
Doxorubicin is associated with several severe and dose-limiting toxicities:
* **Cardiotoxicity:** The most notorious and feared complication. It is dose-related and driven by iron-induced free radicals. It can lead to irreversible cardiomyopathy and [[Heart failure|congestive heart failure]]. Dexrazoxane, an iron-chelating agent, is specifically utilized to prevent and reduce the severity of this free radical cardiotoxicity.
* **Myelosuppression:** A major dose-limiting toxicity. Maximal [[leukopenia]] usually manifests during the second week of therapy, recovering by the fourth week. Thrombocytopenia and [[Definition and Classification of Anemia|anemia]] follow a similar but generally less pronounced pattern.
* **Extravasation Necrosis:** Doxorubicin is a powerful vesicant. Inadvertent extravasation during IV infusion causes severe local [[tissue necrosis]] and damage.
* **Allergic "Flare":** Patients may develop erythematous streaking near the infusion site; this is a benign local allergic reaction and should be clinically distinguished from true extravasation.
* **Radiation Recall:** The drug can induce severe local toxicity in previously irradiated tissues (such as the skin, heart, lung, esophagus, or GI mucosa) even if the two therapies are not given at the exact same time.
* **Mucosal and Dermatological:** Commonly causes reversible [[Alopecia Areata|alopecia]], stomatitis, mucositis, nausea, [[Epidemiology & control of acute diarrheal disease|diarrhea]], and vomiting.

### Drug Interactions
* **Cardiac Agents:** The risk of cardiotoxicity is significantly amplified if co-administered with [[trastuzumab]]. 
* **Other Interactions:** Notable pharmacological interactions exist with [[phenytoin]] and [[digoxin]], potentially altering their therapeutic levels.

### Clinical Monitoring Requirements

| Parameter | Clinical Rationale |
| :--- | :--- |
| **Cardiac function** | Baseline and periodic evaluation via Echocardiogram (ECHO) or MUGA scan is mandatory to detect early signs of cardiotoxicity. |
| **Complete Blood Count (CBC)** | Monitoring for severe myelosuppression, specifically leukopenia and thrombocytopenia. |
| **Hepatic function** | Doxorubicin is metabolized by the liver; dose adjustments are necessary in hepatic dysfunction. |
| **Renal function** | Assessed to prevent the buildup of toxic metabolites and ensure proper clearance. |

### Fun & Easy Mnemonic
To remember the high-yield facts about Doxorubicin, remember **"DOXO-RUB"**:
* **D** - **D**NA intercalation & **D**ouble-strand breaks
* **O** - **O**ncology uses (lymphomas, breast cancer, sarcomas)
* **X** - **X**-ray recall (**Radiation recall** phenomenon)
* **O** - **O**uch! (**Extravasation necrosis** & "flare" reactions)
* **R** - **R**adicals (Generates reactive oxygen species)
* **U** - Use **Dexrazoxane** to protect the heart!
* **B** - **B**one marrow suppression (**Myelosuppression**)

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
