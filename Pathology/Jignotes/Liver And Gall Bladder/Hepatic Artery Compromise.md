---
status: pending
tags: []
subject: Pathology
topic: Liver And Gall Bladder
up: 648
---

# Hepatic Artery Compromise

### Anatomy and Physiology of Hepatic Blood Supply

The liver is uniquely protected against ischemic injury due to its robust **dual blood supply**. 
*   **Portal vein**: Supplies approximately 70% of the blood volume and contains nutrient-rich, deoxygenated blood from the splanchnic bed.
*   **Hepatic artery**: Supplies approximately 30% of the blood volume but provides the majority of the oxygen required by the hepatic parenchyma and the exclusive blood supply to the biliary tree.

Because of this dual perfusion, an isolated **hepatic artery compromise** does not routinely cause massive necrosis of the liver lobules, as the portal venous flow can often compensate for the parenchymal oxygen demand.

### Etiology of Hepatic Artery Compromise

Obstruction or compromise of the hepatic artery or its branches can occur due to various local or systemic pathological events:
1.  **[[Thrombosis]]**: Can occur secondary to atherosclerosis, hypercoagulable states, or trauma.
2.  **Thromboembolism**: Emboli originating from the left heart, such as in cases of vegetative endocarditis or mural thrombi following a [[Myocardial Infarction)|myocardial infarction]].
3.  **[[Vasculitis]]**: Inflammatory occlusion of medium-sized arteries, classically seen in **[[polyarteritis nodosa]]** (PAN).
4.  **Surgical Trauma/Ligation**: Accidental or intentional ligation during abdominal surgeries.
5.  **Liver transplantation**: Hepatic artery thrombosis is a dreaded complication post-transplant, leading to severe graft dysfunction.

> [!warning] Diagram Alert
> Flowchart illustrating the dual blood supply of the liver and the distinct downstream effects of hepatic artery vs. portal vein obstruction

### Pathophysiology and Clinical Consequences

While the hepatic parenchyma might survive an arterial occlusion, specific structures within the liver are highly vulnerable:

*   **Biliary Ischemia**: The intrahepatic and extrahepatic bile ducts are strictly dependent on the peribiliary capillary plexus fed by the hepatic artery. Thus, an arterial compromise directly leads to **ischaemic cholangiopathy**, strictures, or massive **biliary necrosis**. 
*   **Hepatic Infarction**: Occurs rarely, but when it does, it is usually because the occlusion happens in smaller intrahepatic terminal branches where collateral circulation is poor, or if the patient has concurrent shock or [[heart failure]] limiting portal compensatory flow.
*   **[[Cystic lesions of the Liver#Pyogenic Liver Abscess|Pyogenic liver abscess]]**: Necrotic tissue serves as a nidus for infection. Bacteria can seed the ischemic area via the portal circulation, resulting in localized abscess formation.

### Morphologic Features of Hepatic Infarcts

If **hepatic artery compromise** leads to true tissue death, it manifests anatomically as an **ischaemic infarct** (pale or anaemic infarct). 

*   **Gross Appearance**:
    *   Typically presents as a localized, **wedge-shaped area** with its apex pointing towards the occluded vessel.
    *   Initially, the area may appear red and congested, but within a few days, it becomes distinctly pale, yellow-white, and sharply demarcated from the surrounding normal liver tissue.
*   **Microscopic Features**:
    *   Characterized by classic **coagulative necrosis**. 
    *   The basic cellular outlines (ghost cells) of the [[Bilirubin Metabolism|hepatocytes]] are preserved, but they lack intact nuclei and show an intensely eosinophilic cytoplasm.
    *   The margins of the infarct feature an active **inflammatory reaction**, initially predominated by [[Leukocyte Classification#Neutrophils|neutrophils]], which is later replaced by [[macrophages]] and organizing **granulation tissue**.

### Differential Diagnosis: Hepatic Artery Infarct vs. Infarct of Zahn

It is vital to differentiate a true hepatic infarct (due to arterial occlusion) from an Infarct of Zahn (due to portal vein occlusion), as they have entirely different morphologies and pathogeneses.

| Feature | True Hepatic Infarct | Infarct of Zahn |
| :--- | :--- | :--- |
| **Vessel Compromised** | Hepatic artery | Portal vein branches |
| **Nature of Lesion** | True ischaemic necrosis | Non-ischaemic (Pseudo-infarct) |
| **Gross Appearance** | Pale / Anaemic, wedge-shaped | Sharply defined red-blue (haemorrhagic) area |
| **Microscopic Findings** | Coagulative necrosis of hepatocytes | Severe sinusoidal dilatation, congestion, and hepatocyte atrophy (NO necrosis) |

### 🧠 Mnemonic for Hepatic Artery Compromise Complications
To remember the primary structures damaged by Hepatic Artery Thrombosis, remember **"HAT damages the HAT"**:
*   **H**epatic
*   **A**rtery 
*   **T**hrombosis damages the...
*   **H**epatocytes (focal pale infarcts)
*   **A**bscess formation (nidus for pyogenic abscess)
*   **T**ree (Biliary **T**ree necrosis - most critical!)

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
