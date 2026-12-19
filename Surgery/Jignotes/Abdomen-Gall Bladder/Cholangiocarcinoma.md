---
status: pending
tags: []
subject: Surgery
topic: Abdomen-Gall Bladder
up: 342
---

# Cholangiocarcinoma

**Cholangiocarcinoma** is a malignancy arising from the epithelial cells of the bile ducts. It can occur anywhere along the biliary tree, from the small intrahepatic bile ducts to the common bile duct.

### Aetiology and Risk Factors
Several conditions causing chronic inflammation or cholestasis predispose to the development of cholangiocarcinoma.

*   **Primary Sclerosing Cholangitis (PSC):**
    *   Autoimmune condition causing inflammatory fibrosis and multiple strictures.
    *   Strong association with **[[Inflammatory Bowel Disease]]**, particularly Ulcerative Colitis.
    *   *Diagnostic feature:* **Beaded appearance** of the biliary tree on imaging.
    *   Autoantibodies: p-ANCA (Anti-neutrophil cytoplasmic antibodies), Anti-nuclear antibodies (ANA), Anti-smooth muscle antibodies (ASMA).
*   **Parasitic Infections:**
    *   *[[Clonorchis sinensis]]* (Chinese liver fluke).
    *   *Opisthorchis viverrini* (Southeast Asian liver fluke).
    *   These cause biliary tract damage and chronic inflammation.
*   **Congenital Anomalies:**
    *   **Choledochal Cysts**: Increased risk of malignancy; requires excision.
    *   **Caroli’s Disease**: Congenital dilation of intrahepatic bile ducts.
    *   Abnormal pancreatobiliary duct junction.
*   **Chemical Agents:**
    *   Thorotrast (Thorium dioxide - contrast agent used historically).
    *   Vinyl chloride.
    *   Dioxin.
    *   Asbestos.
*   **Other Factors:**
    *   Hepatitis B and C infection.
    *   Obesity and Diabetes Mellitus.
    *   Non-alcoholic fatty liver disease.

### Classification
Cholangiocarcinomas are classified based on their anatomical location:

1.  **Intrahepatic Cholangiocarcinoma:** 
    *   Arises within the liver parenchyma (2nd most common primary hepatic neoplasm after [[Hepatocellular Carcinoma]]).
2.  **Perihilar Cholangiocarcinoma (Klatskin Tumours):**
    *   **Most common site** (Hilar region).
    *   Located at the confluence of the right and left hepatic ducts.
    *   Classified using the **Bismuth-Corlette classification**.
3.  **Distal Cholangiocarcinoma:**
    *   Arises from the extrahepatic bile duct distal to the cystic duct junction.
    *   Clinically behaves like a **Periampullary Carcinoma**.

### Clinical Features
*   **[[Post-Hepatic Jaundice|Obstructive Jaundice]]:** The classic presentation. It is often painless and progressive.
*   **Pruritus:** Due to bile salt deposition.
*   **Weight loss and Anorexia:** Common in malignancies.
*   **Abdominal Pain:** Usually vague right upper quadrant pain.
*   **Courvoisier’s Law:**
    *   **Distal CBD Tumours:** The gallbladder may be palpable (distended) because the obstruction is distal to the cystic duct.
    *   **Klatskin Tumours:** The gallbladder is **not palpable** (collapsed) because the obstruction is proximal to the insertion of the cystic duct.

### Investigations
*   **Biochemical:**
    *   **[[Liver Function Tests]]**: Cholestatic pattern (Elevated Conjugated Bilirubin, markedly elevated Alkaline Phosphatase ALP and GGT).
    *   **Tumour Marker:** **CA 19-9** (Carbohydrate Antigen 19-9) is commonly elevated.
*   **Imaging:**
    *   **MRCP (Magnetic Resonance Cholangiopancreatography):**
        *   **Investigation of Choice (IOC)**.
        *   Non-invasive; provides excellent visualization of the biliary tree anatomy and the level of block.
    *   **Ultrasound Abdomen (USG):** Initial screening; shows dilated intrahepatic biliary radicles (IHBR).
    *   **CECT (Contrast Enhanced CT):** Essential for staging, assessing locoregional extent, vascular involvement (portal vein/hepatic artery), and metastases.
    *   **ERCP (Endoscopic Retrograde Cholangiopancreatography):**
        *   Therapeutic role (stenting).
        *   Diagnostic role: **Brush biopsy** or cytology from the stricture.
    *   **PTC (Percutaneous Transhepatic Cholangiography):**
        *   Preferred for proximal (hilar) lesions if ERCP fails.
        *   Allows for biliary drainage and biopsy.

> [!warning] Diagram Alert
> Bismuth-Corlette classification showing types I, II, IIIa, IIIb, and IV based on involvement of hepatic duct confluence

### Management
Management depends heavily on the anatomical location and resectability of the tumour.

#### 1. Surgical Resection (Curative Intent)
Surgery is the only potential cure but is often limited by vascular invasion or metastases.

| Tumour Location | Surgical Procedure |
| :--- | :--- |
| **Distal CBD** | **[[Surgical resection of Pancreas\|Whipple's Procedure]]** (Pancreaticoduodenectomy) |
| **Supraduodenal** | **Choledochojejunostomy** |
| **Common Hepatic Duct** | **Hepaticojejunostomy** (Roux-en-Y) |
| **Hilar (Klatskin)** | **Portoenterostomy** or Extended Hepatectomy (Resection of liver segments + bile duct) |

#### 2. Palliative Therapy (Unresectable Disease)
For patients with metastases or extensive local invasion, the goal is symptom relief (relief of jaundice).

*   **Biliary Drainage:**
    *   **ERCP + Stenting:** Plastic or Self-Expanding Metallic Stents (SEMS).
    *   **PTC (Percutaneous Transhepatic Biliary Drainage):** If endoscopic drainage is not possible.
*   **Chemotherapy:**
    *   Gemcitabine-based regimens are commonly used.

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
