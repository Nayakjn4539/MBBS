---
status: pending
tags: []
subject: Pathology
topic: Environmental And Nutritional Diseases
up: 322
Date: 2026-09-18
Time: 19:14
video link:
---

# Acetaminophen

### **Acetaminophen Metabolism and Toxicity**

**Normal Metabolism**
*   At therapeutic doses, about 95% of acetaminophen is detoxified in the liver by phase II enzymes.
*   This fraction is excreted in the urine as glucuronate conjugates or sulfate conjugates.
*   Approximately 5% or less is metabolized through the activity of cytochrome P-450 enzymes, primarily CYP2E, into a highly reactive metabolite known as NAPQI (N-acetyl-p-benzoquinoneimine).
*   Under normal conditions, NAPQI is rapidly conjugated with [[glutathione]] (GSH) and safely excreted.

> [!warning] Diagram Alert
> flowchart showing normal acetaminophen metabolism versus metabolism during overdose leading to hepatocyte necrosis

**Pathogenesis of Toxicity (Overdose)**
When taken in large doses, the normal detoxification pathways are overwhelmed, leading to severe hepatocellular injury. 
1.  **Accumulation of NAPQI:** The large dose depletes hepatic glutathione reserves, causing unconjugated NAPQI to accumulate.
2.  **Cellular Damage Mechanisms:** The injury produced by NAPQI involves two distinct but overlapping mechanisms:
    *   **Covalent binding:** NAPQI covalently binds to hepatic proteins, forming protein adducts that cause direct damage to cellular membranes and induce mitochondrial dysfunction.
    *   **Loss of Antioxidant Defense:** The severe depletion of glutathione makes [[Bilirubin Metabolism|hepatocytes]] highly susceptible to secondary injury induced by [[reactive oxygen species]] (ROS) and subsequent [[lipid peroxidation]].

**Factors Exacerbating Toxicity**
*   **Chronic alcoholism:** Alcohol acts as a potent inducer of CYP2E in the liver.
*   Due to this enzyme induction, a higher percentage of acetaminophen is shunted towards the NAPQI production pathway, meaning life-threatening drug toxicity can occur at significantly lower doses in chronic alcoholics.

### **Morphological Changes and Clinical Consequences**

**1. Hepatic Lesions**
*   **Centrilobular necrosis:** The primary histologic hallmark of acute [[Acetaminophen|acetaminophen toxicity]] is coagulative necrosis of hepatocytes in zone 3 (the centrilobular area) of the hepatic lobule. 
*   **Fulminant hepatic failure:** Severe toxicity can manifest as massive necrosis or submassive necrosis, where entire liver lobules or large groups of cells are abruptly wiped out. This acute liver disease presents clinically with [[jaundice]], hepatic encephalopathy, and may require hepatic transplantation to prevent death.

**2. Renal Lesions**
*   **Analgesic nephropathy:** Chronic, long-term use of proprietary analgesic mixtures containing [[aspirin]] and phenacetin or its active metabolite, acetaminophen, can cause severe damage to the kidneys resulting in [[tubulointerstitial nephritis]].
*   This inflammatory interstitial process is often accompanied by [[NSAID-Associated Nephropathy#Renal Papillary Necrosis|renal papillary necrosis]].

### **Comparison: Normal vs. Overdose Metabolism**

| Feature | Therapeutic Dose | Toxic Dose / Overdose |
| :--- | :--- | :--- |
| **Primary Metabolic Pathway** | Phase II conjugation (95%) | CYP2E pathway upregulated (Phase II saturated) |
| **NAPQI Production** | Minimal (<5%) | Markedly increased |
| **Glutathione Levels** | Maintained (conjugates NAPQI) | Depleted |
| **Liver Histology** | Normal | Centrilobular necrosis, lipid peroxidation |
| **Clinical Outcome** | Safe, no toxicity | Fulminant hepatic failure |

**Mnemonic for Acetaminophen Toxicity**
Remember the toxic metabolite **NAPQI**:
*   **N** - **N**ecrosis (Centrilobular necrosis)
*   **A** - **A**lcohol exacerbates toxicity (induces CYP2E)
*   **P** - **P**rotein adducts formed via covalent binding
*   **Q** - **Q**uantity of glutathione is severely depleted
*   **I** - **I**nterstitial nephritis (seen in chronic abuse causing Analgesic nephropathy)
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
