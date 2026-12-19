---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 657
---

# Malignant Biliary Tumours

# Carcinoma of the Gallbladder

Carcinoma of the gallbladder is the most common primary malignant tumor of the extrahepatic biliary tract. It is a highly aggressive cancer with a poor prognosis due to its late presentation and rapid invasion of adjacent structures.

### Epidemiology and Risk Factors
*   **Age and Gender:** It predominantly affects individuals in the 5th to 7th decades of life and has a distinct female preponderance.
*   **[[Cholelithiasis]] (Gallstones):** The most significant risk factor; present in 60% to 90% of cases. The chronic irritation and trauma caused by gallstones strongly predispose the mucosa to malignant transformation.
*   **[[Chronic cholecystitis]]:** Long-standing inflammation with or without stones.
*   **Porcelain gallbladder:** Extensive dystrophic calcification of the gallbladder wall significantly increases the risk of malignancy.
*   **Infections:** Chronic bacterial and parasitic infections of the biliary tract.

### Morphologic Features
Malignant tumors of the gallbladder can present in two primary macroscopic patterns:

#### Gross Pathology
1.  **Infiltrating Type (Most Common):** 
    *   Appears as a poorly defined, irregular area of diffuse thickening and induration within the gallbladder wall. 
    *   The wall becomes excessively firm due to a marked scirrhous growth (fibrotic response).
    *   Deep ulceration is common, leading to direct invasion into the adjacent liver bed.
2.  **Fungating (Polypoid) Type:**
    *   Grows as an irregular, friable, cauliflower-like or papillary mass projecting into the gallbladder lumen.
    *   Simultaneously invades the underlying gallbladder wall.

> [!warning] Diagram Alert
> gross comparison showing the diffuse wall thickening of the infiltrating type versus the exophytic luminal mass of the fungating type of gallbladder carcinoma

#### Microscopic Pathology
*   **[[Adenocarcinoma]] (90%):** Can be papillary, infiltrative, well-differentiated, or poorly differentiated. Most are non-mucin secreting, but a subset known as colloid carcinomas form abundant mucin pools.
*   **[[Squamous cell carcinoma]] or Adenosquamous carcinoma (5-10%):** These arise from areas of squamous metaplasia in the setting of chronic cholecystitis and cholelithiasis.

### Clinical Features
*   Symptoms are often insidious and overlap with chronic cholecystitis or cholelithiasis.
*   Patients typically present with right upper quadrant [[Chronic abdominal pain|abdominal pain]], anorexia, weight loss, nausea, and vomiting.
*   **[[Post-Hepatic Jaundice|Obstructive jaundice]]:** Develops when the tumor infiltrates the extrahepatic bile ducts or porta hepatis.
*   A palpable mass may be present in advanced stages.

---

# [[Cholangiocarcinoma]] (Bile Duct Carcinoma)

Cholangiocarcinoma is a primary malignancy arising from the epithelial lining of the biliary tree, either within the liver (intrahepatic) or outside the liver (extrahepatic). It is the second most common primary malignant tumor of the liver, following [[Hepatocellular carcinoma]] (HCC).

### Epidemiology and Risk Factors
*   **Age and Gender:** Peaks in the 5th to 7th decades. Unlike gallbladder carcinoma, it has an equal male-to-female ratio (1:1).
*   **Precursor Lesion:** Biliary intraepithelial neoplasia (BilIN).

**Mnemonic for Risk Factors: "ST FLOCK"**
*   **S**clerosing cholangitis ([[Primary sclerosing cholangitis]] - highly associated)
*   **T**horotrast exposure (a historically used radiocontrast dye)
*   **F**ibrocystic diseases of the biliary tree (e.g., Caroli's disease, choledochal cysts)
*   **L**iver diseases (Hepatitis B virus, [[Hepatitis C|Hepatitis C virus]], Nonalcoholic fatty liver disease)
*   **O**pisthorchis viverrini (a specific liver fluke)
*   **C**lonorchis sinensis (another prominent liver fluke, prevalent in Asia)
*   **K**latskin tumor (anatomical term for hilar presentation) + stones (Hepatolithiasis)

### Classification and Anatomical Location
*   **Extrahepatic Cholangiocarcinomas (approx. 66%):** Arise in the extrahepatic bile ducts. A classic example is the **Klatskin tumor**, which develops precisely at the hepatic hilum where the right and left hepatic ducts converge.
*   **Intrahepatic Cholangiocarcinomas (approx. 33%):** Arise from the peripheral intrahepatic bile ducts within the liver parenchyma.

### Morphologic Features
#### Gross Pathology
*   **Extrahepatic:** Typically presents as firm, gray, nodular, or constricting annular lesions within the bile duct wall.
*   **Intrahepatic:** Appears as a firm to hard, whitish mass within the liver. It lacks the bile-stained appearance or hemorrhage/necrosis typically seen in HCC.

#### Microscopic Pathology
*   Most are classical **Adenocarcinomas** forming distinct glandular and tubular structures.
*   The neoplastic cells are cuboidal to tall columnar and may secrete mucin.
*   **Absence of Bile:** Unlike hepatocellular carcinoma, the tumor cells in cholangiocarcinoma *do not* synthesize bile.
*   **Desmoplasia:** Characterized by an abundant, dense fibrous stroma (scirrhous response), which makes the tumor feel notably firm and hard.
*   Occasionally, signet-ring cells and adenosquamous patterns may be observed.

> [!warning] Diagram Alert
> microscopic features of cholangiocarcinoma detailing malignant glandular structures embedded in a dense fibrous desmoplastic stroma

### Clinical Features and Spread
*   **Extrahepatic cholangiocarcinoma:** Presents early with painless obstructive jaundice, intense pruritus, pale stools, and dark urine.
*   **Intrahepatic cholangiocarcinoma:** Presents later as an enlarging hepatic mass, leading to weight loss, pain, and malaise.
*   **Metastasis:** Frequently involves regional lymph nodes and spreads hematogenously to the lungs, bones, adrenal glands, and brain. The overall prognosis is exceptionally poor.

---

### Key Differences Between HCC and Intrahepatic Cholangiocarcinoma

| Feature | Hepatocellular Carcinoma | Cholangiocarcinoma |
| :--- | :--- | :--- |
| **Cell of Origin** | Hepatocytes | Biliary epithelium |
| **Bile Production** | Present (tumor cells secrete bile) | Absent (no bile secretion) |
| **Desmoplasia (Fibrous Stroma)** | Minimal or absent | Prominent and dense |
| **Mucin Production** | Absent | Often present |
| **Common Tumor Markers** | Elevated [[Alpha Fetoprotein\|Alpha-fetoprotein]] (AFP) | Elevated Carcinoembryonic antigen (CEA) and CA 19-9 |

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
