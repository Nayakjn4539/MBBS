---
status: pending
tags: []
subject: Radiology
topic: Abdomen
up: 108
---

# Magnetic Resonance Cholangiopancreatography

# Magnetic Resonance Cholangiopancreatography (MRCP)

## Core Principles and Physics
*   **Imaging Basis:** MRCP utilizes *heavily T2-weighted* magnetic resonance imaging sequences. 
*   **Fluid Highlighting:** On T2-weighted MRI, stationary or slow-moving fluids (such as bile and pancreatic juice) appear extremely bright (hyperintense). In contrast, the surrounding solid background tissues and fast-flowing blood in vessels appear dark (hypointense).
*   **No Exogenous Contrast Needed:** Unlike Endoscopic Retrograde Cholangiopancreatography (ERCP) or intravenous cholangiography, MRCP is entirely non-invasive and does not rely on the administration or excretion of exogenous contrast media into the biliary tree. It reliably produces high-quality diagnostic images regardless of the patient's serum bilirubin levels (unlike older intravenous contrast methods which fail in deep jaundice). 
*   **Image Reconstruction:** The acquired data is typically processed using a **Maximum Intensity Projection (MIP)** algorithm. This allows the radiologist to create a 3D summed image of the fluid-filled structures that can be rotated and viewed from multiple angles to display the biliary and pancreatic ducts to their best advantage.

## Standard Acquisition Techniques
*   **Thick-Slab vs. Thin-Slice:** 
    *   *Thick-slab single-shot FSE (Fast Spin-Echo):* Acquired very rapidly (often under 5 seconds) to provide an immediate overview of the entire biliary anatomy. 
    *   *Thin multislice HASTE (Half-Fourier Acquisition Single-shot Turbo spin-Echo):* Provides high-resolution, thin slices (e.g., 4 mm) to improve the visualization of fine ducts and small intraluminal filling defects.
*   **Patient Preparation:** Patients are usually asked to fast. This ensures the gallbladder is distended with bile and minimizes fluid in the stomach and duodenum, which could produce bright T2 signals that obscure the underlying pancreaticobiliary ducts. 
*   **Secretin-Stimulated MRCP:** In cases of chronic pancreatitis, administering intravenous secretin stimulates pancreatic fluid secretion. This increases the volume of fluid in the pancreatic duct, dramatically improving the visualization of the main pancreatic duct and its smaller side branches.

## Clinical Indications and Pathological Findings

### 1. Biliary Calculi (Choledocholithiasis)
*   **Appearance:** Gallstones within the Common Bile Duct (CBD) appear as dark *filling defects* completely surrounded by the bright, fluid-filled duct. This often displays a "meniscus appearance" where the bright bile caps the dark stone. 
*   **Clinical Utility:** MRCP is highly accurate and is the preferred non-invasive method for confirming suspected CBD stones prior to deciding if a therapeutic ERCP is necessary.

### 2. Biliary Strictures
MRCP is excellent for determining the exact level, length, and morphology of biliary strictures, especially when evaluating proximal ducts that ERCP cannot reach due to a complete distal obstruction.
*   **Benign Strictures:** Typically appear as smooth and gradually tapering segments. 
*   **Malignant Strictures:** Usually present as abrupt, irregular narrowing with focal "shouldering" (e.g., seen in cholangiocarcinoma or pancreatic head carcinoma).

### 3. Pancreatic Pathologies
*   **Chronic Pancreatitis:** MRCP reveals irregular dilatation of the main pancreatic duct, creating a classic *chain of lakes* or *string of pearls* appearance. It may also show dilated side branches and multifocal strictures. 
*   **Pancreatic Head Carcinoma:** Often presents with the **Double Duct Sign**, which represents simultaneous obstruction and upstream dilatation of both the Common Bile Duct and the main Pancreatic Duct due to a mass at the pancreatic head. 

### 4. Congenital Anomalies
*   **Choledochal Cysts:** MRCP elegantly demonstrates fusiform or saccular dilatations of the extrahepatic or intrahepatic bile ducts (classified by Todani).
*   **Caroli's Disease (Todani Type V):** Characterized by multiple saccular intrahepatic biliary dilatations. The **Central Dot Sign** (a dark portal vessel completely surrounded by a bright, dilated bile duct) is a classic pathognomonic finding on imaging. 

### 5. Trauma and Surgical Complications
*   MRCP has a well-defined and vital role in assessing iatrogenic trauma, such as post-operative biliary leaks or strictures occurring after laparoscopic cholecystectomy or liver transplantation. 

## MRCP vs. ERCP Comparison

| Feature | MRCP (Magnetic Resonance Cholangiopancreatography) | ERCP (Endoscopic Retrograde Cholangiopancreatography) |
| --- | --- | --- |
| **Invasiveness** | Completely non-invasive. | Invasive (requires endoscopy and sedation). |
| **Clinical Role** | Purely **Diagnostic**. | Both **Diagnostic and Therapeutic** <br> • Stone extraction <br> • Stent insertion <br> • Sphincterotomy. |
| **Contrast Media** | Not required (uses the body's own stationary fluid). | Requires injected iodinated radiocontrast via the ampulla. |
| **Complications** | Very safe. No ionizing radiation. | Carries a known mortality and morbidity risk (0.1–1%), including iatrogenic acute pancreatitis, haemorrhage, or duodenal perforation. |
| **Utility in Total Obstruction** | Can visualize ducts both proximal (upstream) and distal to a complete obstruction. | Cannot visualize ducts proximal to a complete obstruction if the contrast cannot pass the blockage. |
| **Altered Surgical Anatomy** | Ideal for patients with altered surgical anatomy (e.g., Roux-en-Y anastomosis) where endoscopes cannot reach the ampulla. | Often technically impossible in patients with previous gastric or biliary bypass surgeries. |

## Diagnostic Pitfalls and Artifacts

**Mnemonic: Beware F-B-G (Fake Biliary Gallstones)!** 
To easily remember the common causes of *false-positive* filling defects on MRCP that can mimic CBD stones, remember **F-B-G**:
*   **F**low Voids: Signal loss due to turbulent or rapidly flowing fluid mimicking a stone.
*   **B**lood: Hemobilia or blood clots in the biliary tree.
*   **G**as: Pneumobilia (air in the biliary tree), which is very common after previous biliary surgeries, sphincterotomies, or biliary-enteric fistulas.

Additionally, metallic surgical clips (such as those from a previous cholecystectomy) can create magnetic susceptibility artifacts that artificially obscure adjacent ducts or mimic strictures.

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
