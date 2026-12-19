---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 643
---

# Autoimmune Cholangiopathies

Autoimmune cholangiopathies represent a group of immune-mediated chronic liver diseases primarily targeting the biliary tree. These disorders are characterized by progressive inflammation and destruction of bile ducts, ultimately leading to cholestasis, [[fibrosis]], and end-stage liver disease (cirrhosis). The two principal entities in this category are [[Primary Biliary Cirrhosis]] (also known as Primary Biliary Cholangitis) and [[Primary Sclerosing Cholangitis]].

#### Primary Biliary Cirrhosis (PBC)
Primary Biliary Cirrhosis is an autoimmune disorder characterized by the non-suppurative inflammatory destruction of small- and medium-sized intrahepatic bile ducts. 

*   **Target Demographics:** Most commonly affects middle-aged women (peak incidence between 40–50 years of age).
*   **Pathology:** The disease selectively attacks the small and medium-sized intrahepatic bile ducts. The large intrahepatic bile ducts and extrahepatic bile ducts are characteristically spared and remain uninvolved.
*   **Morphologic Features:** 
    *   Dense mononuclear inflammatory cell infiltrate in the portal tracts.
    *   Destruction of the limiting plate and bile ducts.
    *   Occasional presence of Mallory bodies (eosinophilic intracytoplasmic inclusions composed of cytoskeletal intermediate filaments) in degenerating [[Bilirubin Metabolism|hepatocytes]].
*   **Clinical Features:** Insidious onset presenting initially as fatigue and intense pruritus (itching due to elevated serum bile acids), eventually progressing to [[Post-Hepatic Jaundice\|obstructive jaundice]], [[Chronic Liver Disease|hepatomegaly]], and end-stage liver disease. 
*   **Serology:** 
    *   **Antimitochondrial antibodies (AMA):** Positive in **95%** of cases (Highly sensitive and specific).
    *   Antinuclear antibodies (ANA): Positive in ~50% of cases.
    *   Antineutrophil cytoplasmic antibodies (ANCA): Positive in ~40% of cases.

#### Primary Sclerosing Cholangitis (PSC)
Primary Sclerosing Cholangitis is an autoimmune, progressive disorder characterized by chronic inflammation and obliterative fibrosis of the biliary tree. 

*   **Target Demographics:** Predominantly affects young to middle-aged men (peak incidence around 30 years of age).
*   **Pathology:** Causes progressive sclerosing destruction of bile ducts of *all* sizes. However, it predominantly involves the extrahepatic bile ducts and large intrahepatic bile ducts.
*   **Morphologic Features:** 
    *   Concentric, periductal fibrosis classically described as an **"onion-skin" appearance** surrounding the affected bile ducts.
    *   Progressive obliteration of the ductal lumen leading to solid fibrous cords.
*   **Clinical Features & Associations:** 
    *   Presents with symptoms of obstructive jaundice (pruritus, dark urine, clay-colored stools).
    *   **Strong Association:** Highly associated with [[inflammatory bowel disease]] (IBD), specifically [[ulcerative colitis]], which is present in about 70% of PSC patients.
    *   **Malignancy Risk:** Patients carry a significantly increased risk of developing [[cholangiocarcinoma]].
*   **Radiological Features:** A retrograde cholangiogram shows a highly characteristic **"beaded appearance"** due to alternating segments of strictures and normal or dilated uninvolved regions.
*   **Serology:** 
    *   **Perinuclear antineutrophil cytoplasmic antibodies (p-ANCA):** Positive in **65%** of cases.
    *   AMA is rarely positive (only ~5%).

> [!warning] Diagram Alert
> flowchart comparing the anatomical sites of bile duct involvement in primary biliary cirrhosis versus primary sclerosing cholangitis

#### Comparative Summary of Autoimmune Cholangiopathies

| Feature | Primary Biliary Cirrhosis (PBC) | Primary Sclerosing Cholangitis (PSC) |
| :--- | :--- | :--- |
| **Typical Patient** | Middle-aged females (40–50 years) | Young males (~30 years) |
| **Ducts Involved** | Small & medium intrahepatic bile ducts | Bile ducts of all sizes (mainly extrahepatic & large intrahepatic) |
| **Key Serology** | **AMA positive** (95%) | **p-ANCA positive** (65%) |
| **Associated Disease** | Other autoimmune diseases (Sjögren syndrome, thyroiditis) | Ulcerative colitis (in ~70% cases) |
| **Radiological Findings** | Usually normal biliary tree | Characteristic **"beaded appearance"** on cholangiogram |
| **Histopathology** | Mononuclear infiltrates, duct destruction, Mallory bodies | "Onion-skin" periductal fibrosis |
| **Major Complications** | [[Chronic Liver Disease\|Cirrhosis]], hepatic failure | Cirrhosis, cholangiocarcinoma |

#### Easy to Remember Mnemonics

*   **Mnemonic for PBC:** **M**iddle-aged **M**others with **M**itochondrial antibodies (AMA) destroying **M**icro (small) ducts.
*   **Mnemonic for PSC:** **PSC** = **P**-ANCA positive, **S**trictures causing a beaded appearance, **C**olitis (Ulcerative colitis) association.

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
