---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 641
---

# Extrahepatic Biliary Atresia

Extrahepatic biliary atresia is a severe condition characterized by the complete or partial obstruction of the extrahepatic biliary system, resulting in the failure of bile excretion into the intestine. It is a major cause of [[posthepatic jaundice]] in neonates.

#### Pathophysiology and Clinical Significance
*   **Mechanism:** Represents a form of bile duct obstruction leading to the regurgitation of conjugated bilirubin into the circulation.
*   **Biochemical profile:** Characterized by elevated levels of [[Conjugated Billirubin#Conjugated Bilirubin|conjugated bilirubin]] and markedly increased serum alkaline phosphatase (ALP), typical of cholestatic damage.
*   **Management Implications:** Prompt and accurate histopathological diagnosis is critical. Unlike medical causes of neonatal jaundice, extrahepatic biliary atresia requires surgical intervention. 

> [!warning] Diagram Alert
> Flowchart outlining the diagnostic algorithm for neonatal cholestasis, highlighting the divergence between surgical management for Extrahepatic Biliary Atresia and medical management for Neonatal Hepatitis

#### Gross Morphology
Upon macroscopic examination, the liver and biliary tree display highly characteristic findings:
*   **Size and Color:** The liver is enlarged and appears significantly dark green due to retained bile (marked cholestasis).
*   **Biliary Tree:** The affected atretic segments of the biliary system are visibly reduced to firm, fibrous, cord-like structures. 

#### Microscopic Features (Histopathology)
The diagnosis heavily relies on identifying a specific constellation of histological features in a [[liver biopsy]]:
1.  **Ductal Obliteration:** Active inflammation and complete fibrous obliteration of the extrahepatic ducts, with a notable absence of bile within these atretic segments.
2.  **Ductular Reaction:** Marked ductular proliferation accompanied by periductular inflammation in the portal tracts.
3.  **Biliary Stasis:** Prominent cholestasis with the formation of bile thrombi specifically located in the portal area.
4.  **Fibrosis:** Progressive periportal fibrosis that, if left untreated, eventually leads to secondary biliary cirrhosis.
5.  **Parenchymal Changes:** In approximately 15% of cases, the hepatic parenchyma may undergo transformation resembling neonatal hepatitis, presenting with characteristic giant cells.

#### Differential Diagnosis
Histologically, extrahepatic biliary atresia can closely mimic other causes of neonatal cholestasis. The two most important differential diagnoses that must be ruled out are:
1.  **Idiopathic neonatal hepatitis** 
2.  **Alpha-1-antitrypsin deficiency**

**Diagnostic Comparison**

| Feature | Extrahepatic Biliary Atresia | Idiopathic Neonatal Hepatitis |
| :--- | :--- | :--- |
| **Primary Defect** | Fibrous obliteration of bile ducts | Hepatocellular injury/inflammation |
| **Ductular Proliferation** | Prominent | Minimal or absent |
| **Bile Thrombi** | Prominent in portal areas | Variable, usually parenchymal |
| **Giant Cell Transformation** | Present in ~15% of cases | Very common / defining feature |
| **Treatment Approach** | Surgical intervention | Medical management |

> **Mnemonic for Histological Features of Biliary Atresia:**
> Remember the word **CORD**:
> **C**holestasis with bile thrombi
> **O**bliteration of extrahepatic ducts (fibrous)
> **R**eactive ductular proliferation
> **D**evelopment of secondary biliary cirrhosis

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
