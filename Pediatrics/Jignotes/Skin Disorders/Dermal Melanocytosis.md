---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 508
---

# Dermal Melanocytosis

### Pathogenesis of Dermal Melanocytosis
Dermal melanocytosis represents a group of conditions caused by the arrest or entrapment of melanocytes in the dermis instead of the [[epidermis]] during their embryonic migration from the neural crest. Because the pigment is located deeper in the skin (in the dermis), it typically produces a blue, gray, or slate-gray discoloration due to the Tyndall effect. 

---

### Types of Dermal Melanocytosis

#### 1. Mongolian Spots (Mongolian Blue Spots)
Mongolian spots are the most common presentation of dermal melanocytosis, predominantly presenting as a normal physiological variation in neonates.

*   **Epidemiology:** Approximately 80% of Asian and African-American babies are born with or develop these spots in the first few months of life.
*   **Clinical Features:** They present at birth or shortly thereafter as irregular, gray-blue, blue-grey, or darker hyperpigmented macules or patches. 
*   **Common Locations:** Usually located over the sacrum and lumbosacral region (lower back). However, they can be more extensive and involve the buttocks, trunk, and lower extremities.
*   **Course and Prognosis:** They are completely benign. The majority of these lesions spontaneously fade and clear by early childhood or before adulthood. 
*   **Associations:** If a Mongolian spot is seen in combination with a capillary malformation (such as a Port-Wine stain), it may indicate an underlying syndrome known as phakomatosis pigmentovascularis.

> [!warning] Diagram Alert
> clinical photograph showing an infant's lumbosacral region with a diffuse blue-gray Mongolian spot

#### 2. Nevus of Ota (Naevus of Ota)
The [[Nevus of Ota]] is a specific type of dermal melanocytosis localized to the face. 

*   **Clinical Features:** It presents at birth, in infancy, or sometimes in adolescence. It appears as mottled slate-gray and brown hyperpigmented macules. Due to its color, it can sometimes be initially mistaken for bruising, but its unchanging and lasting appearance differentiates the two.
*   **Location:** The pigmentation is strictly distributed in the periorbital region, following the ophthalmic division and maxillary division of the [[trigeminal nerve]] on the face. 
*   **Ocular Associations:** The condition is frequently associated with pigmentation of the eye itself, including slate-gray pigmentation of the [[sclera]] and brown pigmentation of the conjunctiva.
*   **Complications & Monitoring:** Patients require referral for an ophthalmologic review to exclude the development of [[glaucoma]]. The prominent facial pigmentation frequently impacts the child’s psychosocial development.
*   **Course:** Unlike Mongolian spots, the Nevus of Ota is generally permanent. It does not resolve spontaneously and may actually darken and increase in size over time.
*   **Treatment:** The pigmentation can be successfully reduced using an Nd:YAG laser.

*Mnemonic:* **O**ta is in the **O**rbit/Eye (**O**phthalmic branch of Trigeminal).

#### 3. Nevus of Ito (Naevus of Ito)
The Nevus of Ito is pathogenetically and clinically similar to the Nevus of Ota but occurs in a different anatomical distribution.

*   **Clinical Features:** Characterized by blue-grey pigment color in the skin. 
*   **Location:** It affects the shoulder area, neck, upper arms, and upper trunk area.
*   **Course:** It is generally a benign condition, but similar to the Nevus of Ota, it is permanent and does not resolve spontaneously.

*Mnemonic:* **I**to is on the **I**nfraclavicular area / Shoulder.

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
