---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 363
---

# Vessel Dissection

**Definition**
A vessel dissection (also known clinically as a dissecting aneurysm or dissecting haematoma) is a catastrophic structural failure of a blood vessel where blood enters the vessel wall and separates its tissue layers. This separation creates a newly formed blood-filled channel, known as a false lumen, parallel to the true vessel lumen. 

**Pathogenesis**
The creation of the dissection plane generally occurs via two distinct mechanisms:
1. **Intimal Tear**: Blood surges into the tunica media through a structural tear in the tunica intima. The high-pressure, pulsatile blood flow physically forces the layers of the vessel wall apart.
2. **Vasa Vasorum Rupture**: Dissections can also be initiated without a primary luminal tear. In this mechanism, the vasa vasorum (the network of microvessels that supply the thick walls of large arteries) ruptures directly within the tunica media. This forms a localized intramural [[haematoma]] that builds pressure and eventually dissects through the vessel layers.

> [!warning] Diagram Alert
> Cross-section of an artery showing an intimal tear with blood dissecting through the tunica media to form a false lumen, contrasted with a secondary mechanism showing hemorrhage from the vasa vasorum directly into the media.

**Etiology and Risk Factors**
*Note: While the provided sources explicitly link hypertension to dissecting haematomas, additional standard pathological knowledge is included here to provide a complete exam-ready overview of risk factors and clinical classifications.*

*   **[[Systemic Hypertension]]**: The absolute most common risk factor. Chronically elevated pressure causes mechanical stress and hypertrophic changes in the vasa vasorum, leading to ischemic injury and structural weakening of the tunica media.
*   **Connective Tissue Disorders**: Inherited defects in structural proteins weaken the vascular wall matrix. 
    *   *[[Marfan syndrome]]* (defect in fibrillin-1)
    *   *[[Ehlers-Danlos syndrome]]* (defect in collagen synthesis)
*   **Cystic Medial Degeneration**: A specific histological lesion characterized by the fragmentation of elastic tissue and accumulation of amorphous proteoglycans within the tunica media. 
*   **Trauma or Iatrogenic Injury**: Direct mechanical forces such as rapid deceleration injuries (e.g., high-speed motor vehicle accidents) or complications from vascular cannulation during procedures.
*   **Pregnancy**: The risk increases during the third trimester, attributed to hormone-induced vascular remodeling and increased hemodynamic stress.

> **Mnemonic to remember Dissection Risk Factors!**
> **"H-M-C-D-P"** (Heavy Men Can Dissect Properly)
> **H**ypertension
> **M**arfan syndrome
> **C**ystic medial degeneration
> **D**eceleration injury / Trauma
> **P**regnancy

**Morphologic Features**
*   **Macroscopy**: Typically, a transverse or oblique intimal tear (usually 1 to 5 cm long) is identified with sharp, clean edges. 
*   **Dissection Plane**: The cleavage of tissues characteristically occurs within the outer third of the tunica media.
*   **Double-Barrel Aorta**: Occasionally, the dissecting haematoma tracks distally and ruptures back into the true lumen through a second, distal tear. This creates a chronic false channel that eventually becomes lined by [[Mechanisms maintining Fluidity of Blood|endothelium]]. 

**Classification of [[Aortic Dissection]]**
*(Based on standard medical knowledge outside the provided texts)*
*   **Stanford Type A**: Involves the ascending aorta (with or without extension into the descending aorta). These are the most common and carry the highest mortality, requiring immediate surgical intervention.
*   **Stanford Type B**: Involves *only* the descending aorta (originating distal to the left subclavian artery). These are generally managed with aggressive medical therapy (blood pressure control) unless complications arise.

**Comparison: True Aneurysm vs. Vessel Dissection**

| Feature | True Aneurysm | Vessel Dissection |
| :--- | :--- | :--- |
| **Definition** | Localized, abnormal dilation of all three layers of the intact vessel wall | Blood tracking through the tunica media, splitting the vessel wall |
| **Primary Defect** | Wall weakening and thinning | Intimal tear or vasa vasorum rupture |
| **Wall Intactness** | Intact (though attenuated/stretched) | Disrupted/Torn |
| **Appearance** | Saccular or fusiform outward bulge | False lumen formed within the wall layers |

**Clinical Presentation and Complications**
*   **Symptoms**: Patients typically present with the sudden onset of excruciating, "tearing", or "stabbing" chest pain that characteristically radiates to the back, specifically between the scapulae.
*   **Pulse Deficits**: As the false lumen expands, it can compress major arterial branches (e.g., renal arteries, subclavian artery), leading to asymmetric blood pressures in the arms or absent pulses.
*   **Cardiac Tamponade**: A common and rapidly fatal complication that occurs if a retrograde dissection ruptures through the adventitia into the pericardial sac, restricting cardiac filling.
*   **[[Cardiogenic Shock]]**: This can result from severe [[aortic regurgitation]] (if the dissection disrupts the aortic valve ring) or an acute [[Myocardial Infarction)|myocardial infarction]] (if the dissection flap occludes the ostia of the coronary arteries).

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
