---
status: pending
tags: []
subject: Anatomy
topic: Nose
up: 1174
---

# External Nose

### Gross Features of the External Nose

The External nose is a pyramidal projection situated in the midline of the midface, functioning as the first part of the upper respiratory tract. It warms, humidifies, and filters inspired air while also contributing to facial aesthetics. 

*   **Root:** The upper narrow angle continuous with the forehead.
*   **Apex (Tip):** The free anterior projection or prominent lower tip.
*   **Dorsum:** The rounded median ridge connecting the root to the apex.
*   **Nares (Nostrils):** Two ellipsoidal apertures located at the base of the nose, directing inferiorly.
*   **Columella:** The fleshy lower border of the nasal septum that separates the two nares.
*   **Alae (Wings):** The flared lateral boundaries of the nares. 
*   **Alar sulcus:** A groove in the skin demarcating the lateral boundary of the ala from the cheek, joining the nasolabial sulcus.

> [!warning] Diagram Alert
> Anterior and lateral views of the external nose highlighting the bony and cartilaginous skeletal framework

### Skeletal Framework

The skeleton of the external nose is formed by an upper bony part and a lower cartilaginous part.

#### Bony Skeleton
The upper one-third of the external nose is bony and contributes to the rigid piriform aperture. It is composed of:
1.  **Nasal bones:** Paired bones forming the bridge of the nose.
2.  **Frontal processes of the maxillae:** Form the lateral boundaries of the bony nose.
3.  **Nasal part of the frontal bone:** Contains the nasal spine which articulates with the nasal bones.

#### Cartilaginous Skeleton
The lower two-thirds of the nose are supported by hyaline cartilages, providing structural support while maintaining flexibility.
*   **Septal cartilage:** A single, midline cartilage forming the anterior part of the nasal septum.
*   **Lateral nasal cartilages:** Paired, triangular cartilages positioned just below the nasal bones.
*   **Major alar cartilages:** Paired, U-shaped cartilages that form the contour of the apex and the nares. Each consists of a *medial crus* (extending into the columella) and a *lateral crus* (supporting the ala).
*   **Minor alar cartilages:** Small, variable cartilaginous plates situated in the fibroareolar tissue of the ala.

### Skin and Soft Tissue

The skin covering the external nose varies significantly in thickness and adherence across different regions.
*   **Over the dorsum and upper sides:** The skin is thin, mobile, and loosely connected to the underlying nasal aponeurosis.
*   **Over the apex and alae:** The skin is thick, densely adherent to the underlying cartilages, and contains numerous large [[sebaceous glands]].

### Blood Supply

The external nose receives a rich blood supply through anastomoses between branches of the external and internal carotid arteries.
*   **Arterial Supply:**
    *   *Facial artery branches* (External carotid system): Superior labial artery (gives an alar and a septal branch) and the lateral nasal artery.
    *   *Ophthalmic artery branches* (Internal carotid system): Dorsal nasal artery and the external nasal branch of the anterior ethmoidal artery.
*   **Venous Drainage:** Venous blood drains into the facial vein and the ophthalmic veins. Because the ophthalmic veins communicate directly with the cavernous sinus, infections of the external nose can potentially spread intracranially.

### Nerve Supply

*   **Motor Innervation:** The muscles of the external nose (procerus, nasalis, depressor septi) are muscles of facial expression and are supplied by the buccal and zygomatic branches of the [[facial nerve]].
*   **Sensory Innervation:** Provided by the terminal branches of the trigeminal nerve (CN V).
    *   *Ophthalmic nerve (V1):* Supplies the root, bridge, and upper dorsum via the **infratrochlear nerve** and the lower dorsum and apex via the **external nasal nerve**.
    *   *Maxillary nerve (V2):* Supplies the sides and alae of the nose via the nasal branches of the **infraorbital nerve**.

*Mnemonic for Sensory Nerves of the External Nose:* 
**I**nspire **E**very **I**nch ( **I**nfratrochlear, **E**xternal nasal, **I**nfraorbital )

### Embryological Development

The external nose develops during the 4th to 8th weeks of intrauterine life from the fusion of five facial prominences around the stomodeum:
*   **Frontonasal process:** Forms the bridge (root) of the nose.
*   **Fused Medial nasal processes:** Form the dorsum and the tip (apex) of the nose.
*   **Lateral nasal processes (paired):** Form the sides and the alae of the nose.

### Clinical Anatomy

*   **Rhinoplasty:** Cosmetic or reconstructive surgery of the nose. Knowledge of the soft tissue compartments and the cartilaginous framework is crucial. Dissection is typically performed in a sub-SMAS (superficial musculoaponeurotic system) plane to avoid compromising the vascular supply and to prevent soft tissue deformities.
*   **Acne and Boils:** Due to the high density of sebaceous glands at the tip and alae, the lower external nose is a frequent site for acne and furuncles (boils).
*   **Danger Triangle of the Face:** Infections originating in the external nose can spread via the facial vein to the superior ophthalmic vein and subsequently to the cavernous sinus, resulting in a potentially fatal cavernous sinus thrombosis.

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
