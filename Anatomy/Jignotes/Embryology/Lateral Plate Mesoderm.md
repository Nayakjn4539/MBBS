---
status: pending
tags: []
subject: Anatomy
topic: Embryology
up: 172
---
# Lateral Plate Mesoderm

The lateral plate mesoderm is the outermost, thinner portion of the [[intraembryonic mesoderm]], situated lateral to the [[intermediate mesoderm]] and [[paraxial mesoderm]]. During the 3rd to 4th week of embryonic development, it undergoes crucial modifications that lay the groundwork for the body cavities, the cardiovascular system, the appendicular skeleton, and the smooth muscle of the visceral organs.

#### Formation of the Intraembryonic Coelom
During the third week of development, small isolated cavities begin to appear within the lateral plate mesoderm. These cavities rapidly coalesce to form a large, horseshoe-shaped (or inverted U-shaped) cavity called the [[intraembryonic coelom]].

The formation of the intraembryonic coelom is a critical event because it physically splits the lateral plate mesoderm into two distinct layers:
1.  **Somatopleuric mesoderm (Parietal layer)**
2.  **Splanchnopleuric mesoderm (Visceral layer)**

> [!warning] Diagram Alert
> transverse section of the embryonic disc showing the splitting of the lateral plate mesoderm into the somatopleuric and splanchnopleuric layers separated by the intraembryonic coelom

At the extreme cranial margin of the embryonic disc (cranial to the cardiogenic area), the intraembryonic coelom does not extend. This unsplit mass of lateral plate mesoderm remains intact to form the septum transversum, which later contributes to the central tendon of the thoracoabdominal diaphragm and the connective tissue of the [[liver]].

---

### Subdivisions and Derivatives

#### 1. Somatopleuric Mesoderm (Parietal Layer)
This layer remains in direct contact with the overlying ectoderm. At the margins of the embryonic disc, it is continuous with the extraembryonic somatopleuric mesoderm that covers the [[amnion]]. 

**Key Derivatives:**
*   **Appendicular skeleton:** Gives rise to the bones, cartilages, ligaments, and tendons of the upper and lower limbs, as well as the shoulder and pelvic girdles.
*   **Body Wall Connective Tissue:** Forms the [[dermis]] of the skin covering the ventral and lateral body walls, as well as the limbs.
*   **Serous Membranes (Parietal):** Forms the parietal layers of the [[pleura]], [[pericardium]], and [[peritoneum]].
*   **Genitalia:** Contributes to the mesenchyme of the [[external genitalia]].

#### 2. Splanchnopleuric Mesoderm (Visceral Layer)
This layer lies in direct contact with the underlying endoderm. Peripherally, it is continuous with the extraembryonic splanchnopleuric mesoderm that covers the [[yolk sac]]. 

**Key Derivatives:**
*   **Cardiovascular System:** Forms the cardiogenic area (also called the cardiogenic plate), giving rise to [[cardiac muscle]], the endocardial heart tube, the endothelium of blood and lymphatic vessels, and circulating blood cells.
*   **Visceral Smooth Muscle & Connective Tissue:** Provides the smooth muscle layers (e.g., muscularis externa, muscularis mucosae) and connective tissue (e.g., lamina propria, submucosa) for the gastrointestinal tract and associated glands.
*   **Respiratory Tract:** Forms the cartilage, smooth muscle, and connective tissue of the [[trachea]], bronchi, and lungs.
*   **Serous Membranes (Visceral):** Forms the visceral layers of the pleura, pericardium, and peritoneum.

---

### Summary of Lateral Plate Mesoderm Derivatives

| Layer | Associations & Relationships | Major Tissue Derivatives |
| :--- | :--- | :--- |
| **Somatopleuric mesoderm** | Contacts ectoderm; forms the body wall | Appendicular skeleton (limb bones), dermis (ventral/lateral body & limbs), parietal pleura, parietal peritoneum, parietal pericardium |
| **Splanchnopleuric mesoderm** | Contacts endoderm; surrounds the viscera | Cardiac muscle, [[smooth muscle]] of gut and respiratory tract, connective tissue of viscera, visceral pleura, visceral peritoneum, visceral pericardium |
| **Septum transversum** | Unsplit cranial portion of the mesoderm | Central tendon of the [[diaphragm]], connective tissue framework of the liver |

---

### Mnemonic

> **SOMA** builds the **S**keleton and **S**kin (dermis) of the **S**ides and limbs.
> **SPLANchno** supplies the **S**ystems (gut, respiratory smooth muscle) and **S**erous organs. 
> *(Note: "Soma" means body wall, while "Splanchno" means viscera/organs)*

---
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
