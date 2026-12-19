---
status: pending
tags: []
subject: Pathology
topic: Metazoal Infections
up: 311
---

# Schistosomiasis

### Schistosomiasis (Bilharziasis)

**Etiology**
Schistosomiasis is a parasitic disease caused by blood flukes (trematodes) of the genus *Schistosoma*. The three principal species responsible for human disease are:
*   *[[Schistosoma mansoni]]*
*   *[[Schistosoma japonicum]]*
*   *[[Schistosoma haematobium]]*

**Transmission and Life Cycle**
*   **Skin Penetration:** The infectious larval forms (cercariae) traverse unbroken skin by releasing enzymes that dissolve the adhesive proteins holding the [[keratinocytes]] together.
*   **Maturation:** Once inside the human host, they migrate through the circulation, ultimately reaching the hepatic vessels where they mature.
*   **Migration and Egg Laying:** Mature male and female worm pairs migrate and settle in the [[Duplex doppler ultrasound#Venous System|venous system]], commonly localizing to the portal veins or pelvic veins.
*   **Egg Shedding:** Female worms produce hundreds to thousands of eggs daily. These eggs secrete proteases that elicit localized [[inflammatory reactions]] necessary for their passive transfer across the intestine (*S. mansoni* and *S. japonicum*) or bladder walls (*S. haematobium*). Eggs are then shed into the environment via stool or urine.
*   **Intermediate Host:** The life cycle is completed when eggs hatch in water and infect freshwater snails.

> [!warning] Diagram Alert
> Life cycle of Schistosoma species demonstrating skin penetration by cercariae, maturation in hepatic vessels, migration to venous systems, and egg shedding via stool or urine into freshwater environments containing the intermediate snail host

**Pathogenesis and Morphologic Features**
The primary pathology in schistosomiasis is driven by the host's delayed hypersensitivity immune response to the schistosome eggs deposited in the tissues, rather than the adult worms themselves. 

**1. Early Infection (Mainly *S. mansoni* and *S. japonicum*)**
*   **Granuloma Formation:** White, pinhead-sized granulomas scatter throughout the gut and liver.
*   **Egg Morphology:** At the center of the granuloma lies the schistosome egg, which contains a miracidium; over time, this structure degenerates and calcifies.
*   **Cellular Infiltrate:** The inflammatory response is distinctive for helminth infections, composed of [[macrophages]], [[lymphocytes]], [[Leukocyte Classification#Neutrophils|neutrophils]], and abundant [[Neutrophil Structure and Function|eosinophils]].
*   **Pigment Accumulation:** The liver visibly darkens due to the accumulation of regurgitated heme-derived pigments from the schistosome gut. This schistosome pigment is iron-free (similar to malaria pigment) and is engulfed by [[Kupffer cells]] and splenic macrophages.

**2. Late Infection and Chronic Complications**
*   **Gastrointestinal Tract:** Inflammatory patches or pseudopolyps form in the colon.
*   **Liver:** The liver surface becomes bumpy. Sectioning reveals widespread [[fibrosis]] and portal enlargement without intervening regenerative nodules. Because these fibrotic tracts resemble the stem of a clay pipe, this pathognomonic lesion is called pipe-stem fibrosis. 
*   **Portal System:** The dense fibrosis obliterates the portal veins, leading to [[portal hypertension]], severe congestive splenomegaly, [[esophageal varices]], and [[ascites]].
*   **Lungs:** Schistosome eggs may bypass the liver via portal collaterals and lodge in the pulmonary circulation. This induces granulomatous pulmonary arteritis characterized by intimal hyperplasia, luminal organizing thrombi, and angiomatoid lesions (resembling idiopathic pulmonary hypertension), ultimately causing progressive arterial obstruction and cor pulmonale (right-sided heart failure).
*   **Kidneys:** Patients with hepatosplenic schistosomiasis have an increased frequency of mesangioproliferative glomerulopathy or membranous glomerulopathy. This renal injury is driven by the deposition of [[Immunoglobulins|immunoglobulin]] and [[Complement System|complement]], though schistosome antigen is rarely found directly in the glomeruli.

### Clinicopathologic Features by Species

| Feature | *S. mansoni* & *S. japonicum* | *S. haematobium* |
| :--- | :--- | :--- |
| **Primary Target Veins** | Mesenteric and portal veins | Pelvic veins (vesical venous plexus) |
| **Primary Organs Affected** | Liver and intestine | [[Urinary bladder]] |
| **Excretion Route** | Stool | Urine |
| **Major Complications** | Pipe-stem fibrosis, portal hypertension, cor pulmonale | Hematuria, granulomatous inflammation of bladder |

> **Mnemonic for Schistosoma Species Localization**
> **M**ansoni and **J**aponicum -> **M**esenteric veins -> Affects **Gut/Liver** (Stool excretion)
> **H**aematobium -> **H**ematuria -> Affects **Bladder** (Urine excretion)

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
