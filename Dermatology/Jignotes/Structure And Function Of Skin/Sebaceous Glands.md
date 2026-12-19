---
status: pending
tags: []
subject: Dermatology
topic: Structure And Function Of Skin
up: 7
---

# Sebaceous Glands

### Sebaceous Glands: Anatomy and Physiology

> [!warning] Diagram Alert
> anatomy of the pilosebaceous unit showing the hair follicle, sebaceous gland, and sebaceous duct

#### Anatomy of Sebaceous Glands
*   **Distribution:** Found in greatest abundance on the face and scalp. They are widely distributed throughout almost all skin sites **except** the palms and soles.
*   **Structural Association:** They are classically an integral part of the pilosebaceous unit. The gland extrudes its contents through a short sebaceous duct directly into the infundibulum (the upper portion) of the hair follicle. 
*   **Histology:** The glands are composed of lipid-filled pale cells with a foamy appearance. On standard microscopic evaluation, these cells often appear "empty" because the lipid content is washed out during tissue preparation. The sebaceous duct is uniquely lined by a red cuticle that undulates sharply, giving it a characteristic pattern resembling "shark's teeth".

#### Ectopic Sebaceous Glands (Free Sebaceous Glands)
While the vast majority of sebaceous glands are attached to hair follicles, specific specialized glands exist independently as free miniorgans in modified skin and mucosal areas.

| Ectopic Gland Name | Anatomical Location |
| :--- | :--- |
| **Fordyce spots** | Buccal mucosa and vermilion border of the upper lip |
| **Meibomian glands** | Tarsal plate of the eyelids |
| **Zeis glands** | Margin of the eyelids |
| **Montgomery tubercles** | Areola of the female breast |
| **Tyson glands** | Prepuce and mucosa lateral to the penile frenulum |

*Mnemonic to remember locations of Free Sebaceous Glands:* **F**ree **M**onkeys **T**hink **Z**ebras **M**oan 
*   **F**ordyce spots
*   **M**ontgomery tubercles
*   **T**yson glands
*   **Z**eis glands
*   **M**eibomian glands

#### Physiology of Sebaceous Glands
*   **Mode of Secretion:** They utilize **holocrine secretion**. In this process, the entire lipid-filled cell undergoes programmed disintegration, rupturing to release its entire contents into the duct. 
*   **Secretory Product:** **Sebum**.
*   **Composition of Sebum:** The major constituents of human sebum include [[triglycerides]], cholesterol esters, squalene, and wax esters. When secreted onto the skin surface, normal bacterial flora (like Cutibacterium acnes) hydrolyze these into [[free fatty acids]], monoglycerides, and diglycerides.

#### Functions of the Sebaceous Gland
*   **Barrier Maintenance:** Sebum lipids coat the stratum corneum, modulating skin barrier function and aiding in the reduction of transepidermal water loss.
*   **Antimicrobial Properties:** Certain breakdown products, such as sapienic acid (a free fatty acid derived from sebaceous triglycerides), possess potent antimicrobial properties that serve as an innate immune defense against cutaneous pathogens.

#### Hormonal Regulation
*   Sebaceous gland hypertrophy and sebum production are primarily driven by circulating **[[androgens]]** (sex hormones).
*   The glands are exquisitely sensitive to hormonal changes due to the presence of the enzyme **5-alpha reductase**. 
*   5-alpha reductase actively converts circulating [[testosterone]] into the highly potent **[[dihydrotestosterone]] (DHT)** within the gland itself.
*   Dihydrotestosterone binds to local cellular receptors, sharply increasing sebum production. This androgen-mediated overproduction is a central pathophysiological mechanism in the development of [[acne vulgaris]].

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
