---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 644
---

# Primary Biliary cholangitis

### Primary Biliary Cholangitis ([[Primary Biliary Cirrhosis]])

**Overview and Pathogenesis**
Primary Biliary Cholangitis, traditionally referred to as **Primary Biliary Cirrhosis (PBC)**, is an autoimmune disease of the liver that leads to chronic cholestasis. It is characterized by the progressive, immune-mediated destruction of bile ducts, which ultimately disrupts bile flow and causes severe liver damage.

**Pathology and Target Structures**
*   **Targeted Ducts**: The inflammatory destruction is localized strictly to the **small intrahepatic bile ducts** and **medium intrahepatic bile ducts**. 
*   **Spared Ducts**: The **large intrahepatic ducts** and the **extrahepatic biliary structures** are entirely unaffected by the disease process. 
*   **Microscopic Features**:
    *   Epithelial damage and loss of small bile ducts.
    *   The surviving [[Bilirubin Metabolism|hepatocytes]] may accumulate **Mallory bodies** (also known as Mallory hyaline). These are tangled skeins of intermediate filaments visible as dense, eosinophilic inclusions in the perinuclear zone of the cytoplasm.
*   **Gross Features and Progression**: 
    *   As the disease advances, it leads to **end-stage liver disease**.
    *   The liver becomes hard and finely granular. 
    *   A characteristic yellow-green pigmentation of the liver is observed due to long-standing biliary stasis.

> [!warning] Diagram Alert
> Histopathological view of a portal triad demonstrating lymphocytic destruction of a small intrahepatic bile duct and the presence of Mallory bodies in adjacent hepatocytes

**Laboratory and Serological Diagnosis**
The diagnosis of Primary Biliary Cirrhosis heavily relies on specific autoimmune serological markers alongside liver function tests indicating cholestatic injury (such as markedly elevated [[alkaline phosphatase]]):
*   **Antimitochondrial antibodies (AMA)**: This is the immunological hallmark of the disease, testing positive in **95%** of patients. 
*   **Antinuclear antibodies (ANA)**: Present in approximately **50%** of cases.
*   **Antineutrophil cytoplasmic antibodies (ANCA)**: Present in about **40%** of cases.

**Mnemonic to Remember PBC Key Features**
**A M A** = **A**utoimmune **M**icro-duct **A**ttack
*(Helps to recall that it is an autoimmune condition characterized by a positive **AMA** that uniquely attacks the small/**micro** intrahepatic bile ducts).*

**Differential Diagnosis: Primary Biliary Cirrhosis vs. [[Primary Sclerosing Cholangitis]]**
It is critical to distinguish PBC from **Primary Sclerosing Cholangitis (PSC)**, another major disease of the biliary tract. 

| Feature | Primary Biliary Cirrhosis (PBC) | Primary Sclerosing Cholangitis (PSC) |
| :--- | :--- | :--- |
| **Ducts Affected** | Small intrahepatic bile ducts and medium intrahepatic bile ducts. | Progressive sclerosing destruction of bile ducts of all sizes, mainly involving large intrahepatic bile ducts and extrahepatic structures. |
| **Antimitochondrial antibodies (AMA)** | 95% Positivity. | 5% Positivity. |
| **Antinuclear antibodies (ANA)** | 50% Positivity. | 6% Positivity. |
| **Antineutrophil cytoplasmic antibodies (ANCA)** | 40% Positivity. | 65% Positivity. |
| **Radiological Features** | Usually normal. | Diagnostic "beaded appearance" of the affected segment on a retrograde cholangiogram. |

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
