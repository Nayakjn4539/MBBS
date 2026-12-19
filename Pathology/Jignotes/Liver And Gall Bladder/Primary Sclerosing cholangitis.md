---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 645
---

# Primary Sclerosing cholangitis

### Primary Sclerosing Cholangitis (PSC)

Primary Sclerosing Cholangitis is an idiopathic, progressive autoimmune disorder characterized by chronic inflammation, fibrosis, and the eventual destruction of both intrahepatic bile ducts and extrahepatic bile ducts. 

#### Epidemiology & Clinical Associations
*   **Demographics:** Unlike many autoimmune diseases, it predominantly affects young to middle-aged men.
*   **Associated Conditions:** The condition is highly associated with [[inflammatory bowel disease]], particularly [[ulcerative colitis]]. 

> [!warning] Diagram Alert
> Flowchart demonstrating the pathogenesis of Primary Sclerosing Cholangitis, showing immune-mediated ductal injury leading to periductal fibrosis, stricture formation, and eventual biliary cirrhosis

#### Clinical Features
*   Patients most commonly present with signs of [[Post-Hepatic Jaundice|obstructive jaundice]]. 
*   As the disease advances, it leads to end-stage liver disease, at which point the liver becomes hard, finely granular, and displays a characteristic yellow-green pigmentation due to chronic cholestasis.

#### Laboratory Findings
*   **Liver Enzymes:** There is a marked elevation of serum alkaline phosphatase.
*   **Serology:** The most significant autoantibody marker is the presence of circulating perinuclear antineutrophil cytoplasmic antibodies (p-ANCA), which are positive in approximately 65% of patients. 
*   **Other Autoantibodies:** Antimitochondrial antibodies (AMA) and antinuclear antibodies ([[Autoimmune Diseases|ANA]]) are generally not a prominent feature, showing only 5% and 6% positivity, respectively.

#### Radiological Features
*   Imaging, specifically a retrograde cholangiogram, is diagnostic for this condition.
*   It demonstrates a classic **beaded appearance** of the biliary tree. This occurs because the fibrotic strictures alternate with focal areas of uninvolved, dilated bile ducts.

#### Morphology & Histopathology
*   A [[liver biopsy]] is often utilized for the accurate staging of advanced cases.
*   **Microscopic Hallmark:** The most distinctive histological feature is concentric, periductal fibrosis which wraps around the affected bile ducts, imparting a classic **onion-skin appearance**. 
*   Over time, this progressive sclerosing destruction obliterates the bile ducts of all sizes.

#### Complications
*   **Biliary Cirrhosis:** A late complication resulting from long-standing biliary obstruction and hepatic parenchymal damage.
*   **Malignancy:** Patients carry a significantly increased risk of developing [[cholangiocarcinoma]].

---

### Comparative Analysis: PBC vs. PSC

Understanding the differences between primary biliary diseases is a high-yield exam topic. 

| Feature | [[Primary Biliary Cirrhosis]] (PBC) | Primary Sclerosing Cholangitis (PSC) |
| :--- | :--- | :--- |
| **Bile Ducts Involved** | Small- and medium-sized intrahepatic bile ducts. Extrahepatic ducts are spared. | Both intrahepatic bile ducts and extrahepatic bile ducts of all sizes. |
| **Serology** | 95% AMA positivity. | 65% p-ANCA positivity. |
| **Radiological Features** | Normal biliary tree imaging. | Diagnostic **beaded appearance** on cholangiogram. |
| **Pathology** | Destructive, non-suppurative granulomatous cholangitis. | Progressive sclerosing destruction with **onion-skin appearance**. |

---

### 💡 Mnemonic for Primary Sclerosing Cholangitis
Remember the "**U**-**P**-**S**-**C**" features to recall key associations of PSC:
*   **U** – Ulcerative Colitis association
*   **P** – p-ANCA positive
*   **S** – Sclerosing (**Onion-skin appearance** / Strictures causing **beaded appearance**)
*   **C** – Cholangiocarcinoma risk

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
