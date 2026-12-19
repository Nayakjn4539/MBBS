---
status: pending
tags: []
subject: Physiology
topic: Red Blood Cell
up: 429
---

# Hepatic Jaundice

**Definition:** [[Jaundice]] (or [[Bilirubin Metabolism|icterus]]) is the yellowish discoloration of the [[sclera]], skin, and mucous membranes due to the deposition of [[bilirubin]]. Hepatic jaundice specifically occurs when the concentration of bilirubin increases in the blood due to diseases of the liver that result in defective conjugation, impaired uptake, or disturbed secretion of bilirubin.

> [!warning] Diagram Alert
> Pathophysiology and steps of bilirubin metabolism in the liver highlighting the specific cellular defects causing hepatic jaundice

### Pathophysiology
Hepatic jaundice, also known as hepatocellular jaundice, is primarily caused by damage or dysfunction of the hepatocytes (liver cells). The pathogenesis involves one or more of the following defects in the hepatic phase of bilirubin metabolism:
*   **Decreased Uptake:** Impaired transport and uptake of unconjugated bilirubin from the bloodstream into the liver cells.
*   **Defective Conjugation:** Impairment or deficiency of the enzyme UDP-glucuronyl transferase (or UGT), which normally conjugates bilirubin with [[glucuronic acid]] to make it water-soluble.
*   **Disturbed Secretion:** Inability of the hepatocytes to properly secrete [[Conjugated Billirubin#Conjugated Bilirubin|conjugated bilirubin]] into the bile canaliculi due to liver cell damage or swelling. 
*   *Net Result:* Because the liver can still conjugate some bilirubin but struggles to excrete it into the biliary system, and damaged cells leak the conjugated form back into the bloodstream, there is typically an elevation of *both* unconjugated bilirubin and conjugated bilirubin in the blood.

### Common Causes
*   Acute hepatitis (e.g., viral infections leading to hepatic necrosis)
*   [[Chronic Liver Disease|Cirrhosis]] of the liver 
*   Hepatotoxicity (due to drugs, alcohol, or environmental poisons)
*   Genetic enzyme deficiencies, such as [[Crigler-Najjar syndrome]] (deficiency of UDP-glucuronyl transferase) and Gilbert disease.

### Laboratory Diagnosis
Diagnostic [[liver function tests]] are crucial to differentiate hepatic jaundice from hemolytic jaundice (prehepatic) and [[Post-Hepatic Jaundice|obstructive jaundice]] (posthepatic). 

| Parameter | Finding in Hepatic Jaundice |
| :--- | :--- |
| **Serum Unconjugated Bilirubin** | Increased |
| **Serum Conjugated Bilirubin** | Increased |
| **Urine Urobilinogen** | Increased |
| **Urine Bilirubin** | Present |
| **Fecal Stercobilinogen** | Normal or decreased |
| **Transaminases ([[Aspartate transaminase\|AST]] / [[Alanine transaminase\|ALT]])** | Markedly increased (indicates direct hepatocellular damage) |
| **[[Alkaline Phosphatase]]** | Normal or slightly increased |
| **[[Bilirubin Metabolism\|Van den Bergh reaction]]** | Biphasic |

### Clinical Manifestations
*   **Coloration:** Yellowish discoloration of the sclera and skin.
*   **Urine:** The urine appears dark due to the renal excretion of water-soluble conjugated bilirubin.
*   **Feces:** Stools may be normal or slightly pale, depending on the degree to which [[bile]] flow into the intestine is compromised.
*   **Systemic Features:** Depending on the etiology, patients may present with tender hepatomegaly (enlarged liver), [[ascites]], or signs of hepatic encephalopathy if the liver's detoxification capacity is severely compromised.
*   **Neurological Risk:** In severe genetic defects like Crigler-Najjar syndrome type I, un-conjugated bilirubin levels can rise precipitously, cross the Blood-Brain Barrier, and cause severe neurological injury known as [[Pre-Hepatic Jaundice\|kernicterus]].

**Mnemonic:**
To easily remember the Van den Bergh reaction results for differentiating the three types of jaundice, remember **"HI OD HB"**:
*   **H**emolytic = **I**ndirect (*"HI"*)
*   **O**bstructive = **D**irect (*"OD"*)
*   **H**epatic = **B**iphasic (*"HB"*)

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
