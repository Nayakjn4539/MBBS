---
status: pending
tags: []
subject: Dermatology
topic: Vascular Disorders
up: 167
---

# Hereditary Hemorrhagic Telangiectasia

### Hereditary Hemorrhagic Telangiectasia ([[Vascular Anomalies|Osler-Weber-Rendu Disease]])

Hereditary hemorrhagic telangiectasia (HHT), frequently referred to as Osler-Weber-Rendu disease or Osler's disease, is a multisystemic vascular disorder characterized by the presence of small tufts of dilated capillaries scattered over the mucous membranes and the skin. The primary structural flaw involves direct arteriovenous connections lacking an intervening capillary bed. 

#### Genetics and Pathophysiology
Hereditary hemorrhagic telangiectasia is inherited as an autosomal dominant trait. The pathogenesis is heavily tied to disrupted transforming growth factor-β ([[Cytokines|TGF-β]]) signaling pathways. The abnormal signaling leads to unchecked vascular endothelial growth factor (VEGF) production, which promotes the formation of disorganized and tortuous [[blood vessels]]. 

The majority of cases (approximately 85%) are caused by mutations in the genes encoding homodimeric integral membrane glycoproteins that serve as TGF-β receptors. The specific genetic variants include:
*   **HHT1**: Caused by mutations in the endoglin gene (*ENG*). Patients possess a higher prevalence of pulmonary arteriovenous malformations.
*   **HHT2**: Caused by mutations in the ALK-1 gene (*ACVRL1*). Patients generally exhibit a milder phenotype and later age of onset, but have a higher rate of liver manifestations.
*   **Juvenile polyposis-HHT overlap syndrome**: Caused by mutations in the *MADH4* (*SMAD4*) gene, which acts as a downstream effector of TGF-β signaling.

> [!warning] Diagram Alert
> diagram illustrating the normal capillary bed versus the direct arteriovenous connections seen in hereditary hemorrhagic telangiectasia

#### Clinical Features

**Mucocutaneous Findings**
*   **Telangiectases**: Slightly elevated, red-to-purple tufts of dilated capillaries. These predominantly develop on the lips, [[tongue]], palate, nasal mucosa, ears, palms, fingertips, nailbeds, and soles.
*   **Age of Onset**: Telangiectases generally first appear on the undersurface of the tongue and the floor of the mouth at puberty and tend to increase in number during middle age. 
*   **[[Etiology and Management of Epistaxis|Epistaxis]]**: Spontaneous, recurrent nosebleeds represent the most frequent and persistent clinical sign. Worsening epistaxis may be an early indicator of high-output cardiac failure resulting from internal arteriovenous malformations.

**Systemic and Visceral Involvement**
*   **[[Upper GI bleeding|Gastrointestinal Bleeding]]**: Melena and chronic gastrointestinal hemorrhage arise from gastrointestinal telangiectasias. Bleeding is the presenting sign in up to 25% of patients, with 40-50% eventually developing gastrointestinal bleeding over their disease course. 
*   **Chronic Anemia**: Persistent [[iron deficiency anemia]] requiring iron supplementation and blood transfusions is characteristic of severe cases. 
*   **Arteriovenous Malformations (AVMs)**: 
    *   *Pulmonary and CNS*: Pulmonary AVMs and central nervous system AVMs commonly appear later in life. They carry a high risk of lethal pulmonary hemorrhage or intracranial hemorrhage.
    *   *Hepatic*: Diffuse intrahepatic shunting (from the hepatic artery directly to the hepatic vein, bypassing the liver parenchyma) can cause liver failure or high-output cardiac failure.
*   **Other Organs**: Lesions may also cause bleeding in the kidneys, [[spleen]], [[bladder]], and meninges. [[Spleenomegaly and Hypersplenism#Splenomegaly|Splenomegaly]] may be present.
*   **Exacerbating Factors**: Pregnancy can significantly exacerbate the clinical manifestations of HHT.

#### Diagnostic Criteria
The clinical diagnosis of HHT is standardized using the **Curaçao Criteria**. 

| Criterion | Description |
| :--- | :--- |
| **1. Epistaxis** | Spontaneous, recurrent nosebleeds. |
| **2. Telangiectases** | Multiple lesions at characteristic sites, including the lips, oral cavity, fingers, and nose. |
| **3. Visceral Lesions** | Presence of gastrointestinal telangiectasia, or pulmonary, hepatic, cerebral, or spinal AVMs. |
| **4. Family History** | One affected first-degree relative with HHT. |

*   **Definite diagnosis**: 3 or 4 criteria met.
*   **Possible diagnosis**: 2 criteria met.

> **Mnemonic for HHT Diagnosis:** 
> **T**ell **E**very **V**essel's **F**amily (TEVF)
> *   **T**elangiectasias (mucocutaneous)
> *   **E**pistaxis (recurrent)
> *   **V**isceral AVMs
> *   **F**amily history

#### Screening and Prophylaxis
*   **Asymptomatic Screening**: Due to the severe risks of cerebral hemorrhage, pulmonary hemorrhage, and cerebral abscesses, asymptomatic patients must be screened for cerebral and pulmonary AVMs. 
*   **Infection Prophylaxis**: Because of the bypass of the pulmonary capillary bed (which normally filters bacteria), patients are at an increased risk of developing a cerebral abscess. Antibiotic prophylaxis is advocated before undergoing dental work or contaminated skin procedures.

#### Treatment and Management
Treatment relies on supportive care, targeting complications, and identifying asymptomatic AVMs before they trigger major events. 

*   **Epistaxis Management**: 
    *   Estrogen therapy and tamoxifen are used to reduce the tendency of nosebleeds.
    *   Topical [[tranexamic acid]] can help control acute episodes.
    *   Dermoplasty of the bleeding nasal septum (replacing the mucous membrane with skin from the thigh or buttock). 
    *   Repeated laser treatments of the nasal and gastrointestinal mucosa.
*   **Anemia Management**: Supportive care with iron replacements and red blood cell transfusions for bleeding episodes.
*   **Visceral AVM Management**:
    *   Interventional radiology utilizing selective embolization is the preferred technique for pulmonary and CNS AVMs to avoid invasive surgeries.
    *   Liver transplantation is indicated for patients facing liver failure or high-output heart failure secondary to hepatic AVMs.
*   **Medical & Anti-Angiogenic Therapies**:
    *   VEGF inhibitors, such as [[thalidomide]] and [[lenalidomide]], successfully reduce gastrointestinal bleeding and transfusion dependence. 
    *   Intravenous [[bevacizumab]] (a monoclonal antibody against VEGF) is highly effective in severely ill patients. It reduces the size and flow of hepatic AVMs, reverses heart and liver failure, and cuts transfusion requirements. It can also be administered as a topical spray or submucosal injection for refractory epistaxis.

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
