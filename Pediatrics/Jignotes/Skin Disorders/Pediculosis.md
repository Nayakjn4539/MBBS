---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 543
---

# Pediculosis

### **Etiology and Pathogenesis**
Pediculosis is an infestation caused by obligate ectoparasitic lice that feed on human blood. Their saliva produces severe itching and local inflammation. Humans are the sole host for these parasites, and they can only survive for a short time off the body. 

Three species of lice infest humans:
1.  ***Pediculus humanus capitis*** (head louse)
2.  ***Pediculus humanus corporis*** (body louse)
3.  ***Phthirus pubis*** (pubic louse or crab louse)

A single female louse may live for several weeks and can lay up to 120 ova. These ova, commonly known as **nits**, are firmly attached (cemented) to the hair follicles close to the scalp.

### **Transmission**
*   **Head lice:** Highly contagious and transmitted by direct personal contact or via fomites (e.g., combs, brushes, hats, bedding, towels, and cuddly toys). 
*   **Pubic lice:** Infestation in children is infrequent. It is usually acquired from infested parents. However, if found in the genital region, the possibility of sexual abuse must be strongly considered.

> [!warning] Diagram Alert
> Illustration showing the life cycle of a head louse, depicting the adult louse, nits attached to a hair shaft, and the transmission pathways via fomites or direct contact

### **Clinical Features**
*   **Head Louse Infestation:**
    *   Manifests as severe scalp pruritus (itching), which is often worse at night.
    *   While adult lice are mobile and difficult to spot, **nits** (egg capsules) are easily visualized. They are firmly cemented to the hair shaft and can be slid along the hair but cannot be flicked off (unlike dandruff).
    *   **Complications:** Intense scratching often leads to [[Secondary Skin Lesions#Excoriation|excoriation]], eczematization, secondary bacterial infection (recurrent pyoderma of the scalp), and painful occipital lymphadenopathy.
*   **Pubic Louse Infestation:**
    *   In children, pubic lice may abnormally involve the eyelashes and eyebrows, presenting as *phthiriasis palpebrarum*. 

### **Diagnosis**
Diagnosis is primarily clinical, based on the identification of severe pruritus and the direct visualization of live lice or firmly attached nits on the hair shafts.

### **Management**

#### **General Measures**
*   **Contact Tracing:** All family members and close household contacts should be evaluated and treated simultaneously to prevent cross-infestation.
*   **Environmental Control:** Washing of combs, brushes, bedding, towels, and soft toys in hot water is routinely advised, although its absolute value in preventing re-infection is debated as lice survive poorly off the scalp.
*   **Wet Combing:** Regular wet combing using a fine-toothed comb (nit comb), preferably after the application of a hair conditioner, significantly facilitates the mechanical removal of nits.

#### **Pharmacotherapy (Pediculicides)**
*   **[[Permethrin]] (1% lotion):** Applied as a single 10-minute application to wet hair followed by rinsing. A repeat application is usually required after 7 days.
*   **[[Medical Entomology Insecticides and Control Measures|Malathion]] (0.5% water-based lotion):** Applied to dry hair and left on for 6 hours. It is heavily ovaricidal and has a residual effect; therefore, a second application is usually not required. 
*   **Gamma benzene hexachloride (Lindane 1%):** A single overnight application to dry hair followed by rinsing. A second application may be used after 7 days. 
*   **Spinosad (0.9% suspension):** Applied as a single 10-minute application.
*   **Dimeticone shampoos:** Readily available over-the-counter; they work via a physical mode of action to coat and suffocate the lice.
*   **Alternative Therapies:** Solutions containing isopropyl myristate and cyclomethicone, or natural sprays containing coconut, anise, and ylang-ylang have also been utilized.

#### **Management of Eyelash/Eyebrow Involvement (*Phthiriasis*)**
*   Mechanical removal of nits adhering to the eyelashes.
*   Local application of 20% fluorescein sodium to the lid margins.
*   Systemic **[[ivermectin]]** therapy is reserved for recalcitrant cases.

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
