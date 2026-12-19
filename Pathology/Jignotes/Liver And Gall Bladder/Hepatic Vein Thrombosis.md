---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 650
---

# Hepatic Vein Thrombosis

### Hepatic Vein Thrombosis ([[Budd-Chiari Syndrome]])

**Definition**
Hepatic vein thrombosis, classically known as Budd-Chiari syndrome, is a vascular disorder characterized by the obstruction of venous outflow from the liver. This occlusion typically occurs at the level of the hepatic veins or the inferior vena cava, leading to severe hepatic congestion, ischemia, and post-hepatic [[portal hypertension]]. 

#### Etiology and Risk Factors
The development of Budd-Chiari syndrome is strongly associated with underlying hypercoagulable states and certain hepatic lesions. 

| Category | Associated Conditions |
| :--- | :--- |
| **Hematologic Disorders** | [[Paroxysmal nocturnal hemoglobinuria]] (PNH) is a highly significant risk factor, and hepatic vein thrombosis is a leading cause of death in these patients. <br> Other myeloproliferative disorders (e.g., [[polycythemia vera]]). |
| **Malignancies** | [[Hepatocellular carcinoma]] (HCC) significantly increases the risk due to direct vascular invasion or tumor-induced hypercoagulability. |
| **Medications** | Use of [[oral contraceptives]] is a well-documented pharmacological trigger. |
| **Systemic Conditions** | [[Antiphospholipid antibody syndrome]], inherited thrombophilia. |

#### Pathophysiology
The obstruction of the hepatic veins leads to a rapid accumulation of blood within the hepatic parenchyma.
1. **Venous Outflow Blockade:** Thrombosis prevents venous drainage, leading to a massive increase in intrahepatic blood volume and pressure.
2. **Post-Hepatic Portal Hypertension:** The back-pressure transmits to the portal vein, resulting in portal hypertension.
3. **Ischemic Injury:** The severe congestion compromises arterial perfusion via the hepatic artery, eventually resulting in centrilobular hypoxia and liver infarction.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of hepatic vein thrombosis leading to hepatic congestion, portal hypertension, and ascites

#### Clinical Features
The clinical presentation can be acute and fulminant or chronic and progressive, depending on the extent and rapidity of the venous occlusion. 

*   **Classic Triad:**
    *   **Painful [[Chronic Liver Disease|hepatomegaly]]:** Rapid stretching of the Glisson's capsule causes severe right upper quadrant pain.
    *   **Massive [[ascites]]:** Accumulation of fluid in the peritoneal cavity driven by increased hydrostatic pressure.
    *   **Jaundice:** Due to ischemic damage to the [[Bilirubin Metabolism|hepatocytes]] and impaired bilirubin metabolism.
*   **Complications of Portal Hypertension:** 
    *   [[Congestive splenomegaly]] (splenic enlargement and congestion).
    *   Formation of [[portosystemic shunts]] such as [[esophageal varices]].

> **Mnemonic for Budd-Chiari Syndrome Presentation:** 
> **"Budd is a PAIN"**
> * **P**ortal hypertension
> * **A**scites (Massive)
> * **I**nfarction of the liver
> * **N**utmeg liver (Hepatomegaly with pain)

#### Morphologic Features
*   **Gross Appearance:** The liver is swollen, tense, and cyanotic (red-purple) due to severe vascular congestion. Cut sections exhibit a mottled, alternating dark red (congested) and pale (ischemic/fatty) appearance, classically termed a nutmeg liver. 
*   **Microscopic Features:** 
    *   Marked centrilobular congestion (Zone 3 of the hepatic acinus).
    *   Hemorrhagic necrosis of hepatocytes in the centrilobular regions.
    *   In chronic cases, organizing thrombi may be seen in the hepatic veins, and prolonged congestion can trigger cardiac cirrhosis (fibrosis radiating from the central veins).

#### Diagnostic Interventions
*   **Imaging:** Abdominal ultrasound with Doppler is usually the first-line diagnostic modality to demonstrate absent or reversed flow in the hepatic veins.
*   **[[Liver Biopsy]]:** Generally avoided via the standard percutaneous route if there is massive ascites or severe coagulopathy. If tissue diagnosis is mandated, a transvenous liver biopsy (transjugular route) is the procedure of choice. A catheter is guided through the jugular vein, right atrium, and inferior vena cava into the patent portions of the hepatic vein to safely obtain hepatic tissue without traversing the peritoneal cavity.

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
