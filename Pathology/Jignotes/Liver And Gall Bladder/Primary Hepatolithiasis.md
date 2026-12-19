---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 640
---

# Primary Hepatolithiasis

**Definition and Overview**
Primary hepatolithiasis refers to the abnormal formation of gallstones within the intrahepatic biliary passages. This condition is notably prevalent in Asian countries and is frequently associated with rural demographic settings.

**Aetiopathogenesis**
The formation of intrahepatic stones is heavily driven by chronic biliary tract infection and biliary stasis. 
*   **Parasitic Infestations:** There is a strong association with liver flukes (such as *[[Clonorchis sinensis]]*) and roundworms (such as *[[Ascaris lumbricoides]]*). 
*   **Enzymatic Hydrolysis:** Infections of the biliary tract result in the release of microbial β-glucuronidase. This enzyme hydrolyzes soluble bilirubin glucuronides into insoluble [[Bilirubin Metabolism|unconjugated bilirubin]].
*   **Stone Precipitation:** The excess unconjugated bilirubin combines with calcium to precipitate as calcium bilirubinate, serving as the primary nidus for the formation of pigment stones.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of pigment stone formation via microbial beta-glucuronidase release and parasitic infestation

**Composition and Morphology of Stones**
*   Stones formed in hepatolithiasis are classically pigment gallstones. 
*   They are primarily composed of calcium bilirubinate and characteristically contain less than 20% [[cholesterol]].
*   Macroscopically, they appear as multiple, small (less than 1 cm in diameter), jet-black, mulberry-shaped, soft stones that can be easily crushed.

**Clinical Features and Complications**
Patients typically present with recurrent bouts of right upper quadrant pain, biliary colic, and features of [[Post-Hepatic Jaundice|obstructive jaundice]]. Chronic intrahepatic stone burden leads to severe structural and neoplastic complications:

| Complication | Pathological Mechanism |
| :--- | :--- |
| **Ascending cholangitis** | Intrahepatic obstruction promotes ascending bacterial infection, which can progress into a life-threatening [[Cystic lesions of the Liver#Pyogenic Liver Abscess\|pyogenic liver abscess]]. |
| **[[Cholangiocarcinoma]]** | Chronic inflammation and chronic mucosal irritation from hepatolithiasis serve as major risk factors for this primary malignancy of the biliary tree. |
| **Secondary biliary cirrhosis** | Long-standing biliary obstruction and associated cholangitis lead to widespread periportal fibrosis and eventual cirrhosis. |

**Mnemonic for Hepatolithiasis & Pigment Stone Risk Factors:**
Remember **"C-A-A-P"** to recall the main etiologies and features:
*   **C** - *Clonorchis sinensis*
*   **A** - *Ascaris lumbricoides*
*   **A** - Asian demographics
*   **P** - Pigment stones (composed of calcium bilirubinate)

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
