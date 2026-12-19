---
status: Done
tags: []
subject: Anatomy
topic: Histology
up: 127
---
# Liver Histology
### Stroma and General Architecture
The liver is enclosed by a thin connective tissue capsule known as Glisson's capsule. This connective tissue extends into the parenchyma, accompanying the blood vessels and biliary ducts to form portal tracts or portal canals.
The structural framework of the liver parenchyma is supported by a delicate meshwork of reticular fibers composed of Type III collagen. Because these fibers stain black with silver impregnation methods, they are frequently referred to as argentophilic fibers.

The ==Space of Mall== (periportal space) is a small connective tissue gap located between the stroma of the portal canals and the outermost layer of hepatocytes. This space serves as a primary site for lymph formation in the liver. #pganat 

> [!warning] Diagram Alert
> structural organization of the liver showing Glisson's capsule, reticular network, and the Space of Mall in relation to the portal tract

![Space of mall|948](https://media.springernature.com/lw685/springer-static/image/chp%3A10.1007%2F978-3-642-37393-0_142-1/MediaObjects/312468_0_En_142-1_Fig2_HTML.gif)
### Hepatic Parenchyma: Hepatocytes
The liver parenchyma is primarily composed of functional epithelial cells known as hepatocytes.
- **Morphology:** They are large, polygonal cells (20–30 µm in size) arranged in interconnecting plates or cords that are typically one cell thick.
- **Nucleus:** Hepatocytes possess large, spherical, centrally placed euchromatic nuclei (open-phase) with 1 to 2 prominent nucleoli, reflecting high metabolic and synthetic activity. Many hepatocytes are binucleated cells containing 4n amounts of DNA.
- **Cytoplasm:** The cytoplasm is eosinophilic (acidophilic) due to a highly abundant presence of [[mitochondria]] and smooth endoplasmic reticulum (SER). The SER plays a crucial role in the detoxification of drugs and [[cholesterol synthesis]].
- **Lifespan:** Approximately 5 months, with a high capacity for regeneration following tissue loss.

Hepatocytes exhibit three distinct functional surfaces:
1.  **Sinusoidal surface:** Faces the sinusoids and bears numerous [[microvilli]] that project into the perisinusoidal space to maximize surface area for nutrient and molecular exchange.
2.  **Canalicular surface:** Forms the wall of the bile canaliculi.
3.  **Intercellular surface:** Faces adjacent hepatocytes and contains [[gap junctions]] and desmosomes.

### Vascular System and Hepatic Sinusoids
The liver has a unique dual blood supply: the hepatic portal vein supplies 75% of the blood (nutrient-rich, oxygen-poor from the gut), while the hepatic artery supplies 25% (oxygen-rich).
- **Portal Triad:** Branches of the portal vein, hepatic artery, and an interlobular bile duct travel together within the connective tissue septa to form the portal triad.
  - _Mnemonic:_ **PAB**lo's Triad = **P**ortal vein, **A**rtery (hepatic), **B**ile duct.
- **Hepatic Sinusoids:** Blood from both the portal vein and hepatic artery mixes in the hepatic sinusoids. These are specialized, dilated capillaries that separate the plates of hepatocytes.
- **Endothelium:** The sinusoids are lined by a discontinuous endothelium with large fenestrations and a discontinuous basal lamina, allowing free passage of plasma components to the hepatocytes.
- **Venous Drainage:** Blood flows from the sinusoids into the central vein (terminal hepatic venule) $\rightarrow$ sublobular vein $\rightarrow$ hepatic vein $\rightarrow$ [[inferior vena cava]]. Hepatic veins are notable for lacking valves.

### Perisinusoidal Space and Specialized Cells
==The Space of Disse== (perisinusoidal space) is the narrow extracellular gap located between the sinusoidal endothelium and the hepatocytes. Because of the fenestrated endothelium, plasma freely enters this space, bridging the blood to the hepatocyte microvilli. ==During fetal life, this space serves as a primary site for hematopoiesis.== #pganat 

Major specialized cells within the liver include:

| Cell Type                                  | Location                            | Key Histological & Functional Features                                                                                                                                                                                     |
| :----------------------------------------- | :---------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **[[Kupffer cells]]**                      | Lining the hepatic sinusoids        | Stellate [[macrophages]] derived from monocytes; responsible for phagocytosing aged red blood cells, bacteria, and particulate matter.                                                                                     |
| **Ito cells** / **Hepatic stellate cells** | Space of Disse                      | Mesenchymal cells that store [[vitamin A]] in lipid droplets. In liver pathology, they lose their lipid droplets, differentiate into myofibroblasts, and synthesize excess Type III collagen, leading to hepatic fibrosis. |
| **Hepatic stem cells**                     | Near bile canals (Canals of Hering) | Pluripotent, small oval cells capable of differentiating into either hepatocytes or biliary epithelial cells.                                                                                                              |
### The Biliary System
Bile is secreted by hepatocytes and flows centrifugally (away from the central vein towards the portal triad), which is in the exact opposite direction of blood flow.
- **Bile Canaliculi:** Tiny, wall-less channels formed directly by grooves in the plasma membranes of adjacent hepatocytes. They are tightly sealed by tight junctions (occludins and claudins), creating a highly selective blood-biliary barrier.
- **==Canals of Hering==:** Also known as intralobular ductules, these receive bile from the canaliculi and are lined by [[simple cuboidal epithelium]] and hepatic stem cells. #pganat 
- **Interlobular Bile Ducts:** Located in the portal triad, lined by simple cuboidal to columnar epithelium. These eventually merge to form the extrahepatic [[hepatic ducts]].

> [!warning] Diagram Alert
> Flowchart showing the direction of blood flow from portal triad to central vein alongside the counter-current direction of bile flow from canaliculi to the bile duct
```mermaid
graph TD
    subgraph PT["Portal Triad (Periphery of Hepatic Lobule)"]
        HA["Branch of Hepatic Artery (Oxygenated Blood)"]
        PV["Branch of Hepatic Portal Vein (Nutrient-Rich Blood)"]
        BD["Interlobular Bile Duct"]
    end

    HS["Hepatic Sinusoids (Mixed Arterial & Venous Blood)"]
    CV["Central Vein (Center of Lobule)"]
    SLV["Sublobular Vein"]
    HV["Hepatic Veins"]
    IVC["Inferior Vena Cava"]

    HEP["Hepatocytes (Bile Secretion)"]
    BC["Bile Canaliculi (Between Hepatocytes)"]
    CH["Canals of Hering (Intralobular Bile Ductules)"]
    HD["Right & Left Hepatic Ducts"]
    CHD["Common Hepatic Duct"]

    HA -->|"Blood Flow"| HS
    PV -->|"Blood Flow"| HS
    HS -->|"Centripetal Blood Flow"| CV
    CV -->|"Venous Drainage"| SLV
    SLV -->|"Venous Drainage"| HV
    HV -->|"Drains into"| IVC

    HS -.->|"Exchange via Space of Disse"| HEP
    HEP -->|"Bile Secretion"| BC
    BC -->|"Counter-Current Bile Flow"| CH
    CH -->|"Counter-Current Bile Flow"| BD
    BD -->|"Bile Drainage"| HD
    HD -->|"Unite to form"| CHD

    linkStyle 0,1,2,3,4,5,6 stroke:#2e7d32,stroke-width:2px
    linkStyle 7,8,9,10,11 stroke:#ef6c00,stroke-width:2px
```
### Concepts of Liver Architecture (Liver Lobules)
Histologists define the functional organization of the liver using three different geometric models based on anatomical structure, exocrine function, and vascular perfusion:

| Model                                   | Geometric Shape | Central Structure                              | Peripheral Boundaries                       | Functional Significance                                                                                                      |
| :-------------------------------------- | :-------------- | :--------------------------------------------- | :------------------------------------------ | :--------------------------------------------------------------------------------------------------------------------------- |
| **Classical Hepatic Lobule**            | Hexagonal       | Central vein                                   | Portal triads at the corners                | Emphasizes **endocrine/vascular flow**; blood drains from the periphery (portal triad) toward the center (central vein).     |
| **Portal Lobule**                       | Triangular      | Portal triad (specifically the bile duct)      | Central veins at the three corners          | Emphasizes **exocrine function**; bile flows from the periphery (central veins) centripetally toward the center (bile duct). |
| **Liver Acinus** (of Rappaport) #pganat | Diamond or Oval | Distributing vessels between two portal triads | Two adjacent central veins at opposite ends | The true **functional and metabolic unit**. Divided into three zones based on oxygen and nutrient gradients.                 |

**Zones of the Liver Acinus:**
- **Zone 1 (Periportal):** Closest to the blood supply. Highest oxygen and nutrient content. First to undergo active regeneration but highly susceptible to direct blood-borne toxins.
- **Zone 2 (Intermediate):** Transitional zone between Zone 1 and Zone 3.
- **Zone 3 (Perivenular):** Closest to the central vein. Receives the least oxygenated blood. Highly susceptible to ischemic injury and hypoxia (e.g., in congestive heart failure) and is the first to show fat accumulation in alcoholic liver disease.
  - _Mnemonic:_ **Zone 1** is **1**st to get toxins. **Zone 3** is **3**rd in line for oxygen (prone to ischemia).

### Clinical Correlates
- **Cirrhosis:** A chronic condition characterized by hepatocyte necrosis and widespread replacement with fibrous tissue (scarring) driven by activated Ito cells. This destroys the normal lobular architecture, disrupting both blood and bile flow.
- **[[Portal Hypertension]]:** Increased resistance to blood flow through a cirrhotic liver causes high pressure in the hepatic portal vein. This results in the dilation of portacaval anastomoses, presenting clinically as esophageal varices, caput medusae, and splenomegaly.
- **Wilson Disease:** An autosomal recessive disorder caused by a mutation in the ATP7B gene. Defective copper transport leads to toxic copper accumulation in the liver (causing cirrhosis) and the cornea (Kayser-Fleischer rings).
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
