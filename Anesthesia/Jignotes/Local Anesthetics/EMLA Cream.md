---
status: pending
tags: []
subject: Anesthesia
topic: Local Anesthetics
up: 135
---

# EMLA Cream

# EMLA Cream (Eutectic Mixture of Local Anesthetics)

## Overview and Composition
**EMLA** stands for *Eutectic Mixture of Local Anesthetics*. It is a widely used topical local anesthetic designed to overcome the barrier of intact human skin. 

*   **Active Ingredients**: EMLA is a 1:1 mixture of two amide local anesthetics: **Lidocaine** and **Prilocaine**. 
*   **Concentrations**: It is available as a combination of 5% lidocaine and 5% prilocaine bases in an oil-in-water emulsion, though a half-strength 2.5% lidocaine and 2.5% prilocaine formulation is more commonly used in clinical practice to allow for the application of higher doses with a wider safety margin.

*Explanation of the Eutectic Property*: 
The keratinized layer of human skin provides an incredibly effective barrier against the diffusion of standard water-soluble topical anesthetics. A *eutectic* mixture is formed when the combination of two solid substances results in a melting point that is significantly lower than that of either individual component. By combining lidocaine and prilocaine bases, the resulting mixture exists as a pure liquid oil at room temperature. This oily state is the secret behind EMLA's efficacy, allowing the local anesthetic molecules to successfully permeate intact, keratinized skin.

## Pharmacokinetics and Application Protocol
To achieve optimal analgesia, the application of EMLA requires strict adherence to proper technique and timing. 

1.  **Application Method**: The cream must be applied in a thick layer and covered with an **occlusive dressing** to prevent evaporation and promote dermal absorption.
2.  **Dosage**: Typically, 1 to 2 grams of the cream is applied per 10-cm squared area of skin. 
3.  **Maximum Application Area**: 
    *   Adults: Up to 2000 cm squared.
    *   Children weighing < 10 kg: Capped at 100 cm squared.
4.  **Onset Time**: EMLA has a slow onset of action; it requires a contact time of at least 30 to 60 minutes under the occlusive dressing to provide adequate topical anesthesia. 
5.  **Depth of Penetration**: Analgesia reaches a depth of 3 to 5 mm (generally less than 0.5 cm).
6.  **Duration of Action**: Once the cream is wiped off, the analgesic effect typically lasts for 1 to 2 hours.

## Clinical Indications
EMLA cream is an invaluable tool for minimizing procedural pain, particularly in pediatric anesthesia and for patients with needle phobias. 

*   **Vascular Access**: Painless intravenous cannulation and routine venipuncture.
*   **Superficial Surgical Procedures**: Split-thickness skin graft harvesting, laser removal of port-wine stains, biopsy, mole removal, and circumcision.
*   **Extracorporeal Shock Wave Lithotripsy (ESWL)**: Can be used to blunt the cutaneous pain associated with shock waves.
*   **Pre-treatment for Topical Irritants**: Applying EMLA one hour prior can decrease the incidence and severity of burning pain caused by the application of transdermal capsaicin (8%) patches.

## Contraindications and Precautions
While highly effective, EMLA has specific limitations regarding where and on whom it can be used. 

*Mnemonic for EMLA Contraindications*: ***M***y ***B***aby ***M***ust ***B***e ***S***afe
*   ***M*** - **Mucous Membranes**: Do not apply to mucous membranes due to rapid systemic absorption and high risk of toxicity.
*   ***B*** - **Broken Skin**: Contraindicated on wounds, cuts, or abrasions.
*   ***M*** - **Methemoglobinemia**: Avoid in patients with a genetic predisposition to or history of methemoglobinemia.
*   ***B*** - **Babies < 1 Month**: Strictly contraindicated in neonates under 1 month of age.
*   ***S*** - **Sensitivity**: Contraindicated in patients with known hypersensitivity/allergy to amide-type local anesthetics.

## Side Effects and Complications
*   **Local Dermatological Effects**: EMLA commonly causes mild, localized skin reactions at the application site. These include skin blanching (paleness), erythema (redness), and mild edema.
*   **Methemoglobinemia**: The prilocaine component of EMLA is metabolized in the liver into *o-toluidine*, an oxidizing compound that converts hemoglobin (Fe2+) into methemoglobin (Fe3+). In massive overdoses, or in susceptible populations (like small infants), this can lead to clinically significant methemoglobinemia, impairing oxygen delivery. 
    *   *Treatment*: If severe methemoglobinemia occurs, the antidote is intravenous **Methylene Blue** (1 to 2 mg/kg of a 1% solution over 5 minutes) to reduce the iron back to its oxygen-carrying state.

## Quick Review Table: EMLA Cream Profile

| Pharmacological Parameter | Clinical Details |
| --- | --- |
| **Active Ingredients** | Lidocaine (2.5% or 5%) + Prilocaine (2.5% or 5%) <br> *1:1 Ratio mixture* |
| **Physical State** | Liquid oil at room temperature (Eutectic property) |
| **Required Covering** | Occlusive dressing |
| **Onset of Action** | 30 to 60 minutes |
| **Duration of Analgesia** | 1 to 2 hours |
| **Analgesic Depth** | 3 to 5 mm |
| **Toxic Metabolite** | *o-toluidine* (from Prilocaine) <br> *Risk:* Methemoglobinemia |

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
