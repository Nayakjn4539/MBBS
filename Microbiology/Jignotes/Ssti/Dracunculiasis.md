---
status: pending
tags: []
subject: Microbiology
topic: Ssti
up: 586
---

# Dracunculiasis

### Etiology and Classification
**Dracunculiasis** is a parasitic skin and soft tissue infection (SSTI) caused by the **somatic nematode** (tissue roundworm) known as **[[Dracunculus medinensis]]**, commonly referred to as the **Guinea worm**.

### Hosts and Transmission
*   **Definitive host**: Man.
*   **Intermediate host**: **Cyclops** (also known as water fleas or copepods).
*   **Mode of Transmission**: Infection is acquired strictly through the **ingestion of contaminated drinking water** containing the infected intermediate host (Cyclops) harboring the infective larvae.

### Epidemiological Profile
| Feature | Description |
| :--- | :--- |
| **Common Name** | Guinea worm disease |
| **Causative Agent** | Dracunculus medinensis |
| **Habitat in Man** | Subcutaneous tissues |
| **Infective Form** | Larvae residing inside Cyclops |

### Pathogenesis and Life Cycle
> [!warning] Diagram Alert
> Flowchart illustrating the life cycle of Dracunculus medinensis, showing ingestion of Cyclops, larval migration to subcutaneous tissue, blister formation, and release of larvae into water

1.  **Ingestion**: Humans drink unfiltered water containing infected **Cyclops**.
2.  **Penetration**: The Cyclops are destroyed by gastric acid, releasing the infective larvae. The larvae penetrate the host's intestinal wall and migrate through the retroperitoneal space.
3.  **Maturation**: They mature and mate. The male worm typically dies, while the gravid female worm migrates to the **subcutaneous tissues**, predominantly in the lower extremities.
4.  **Emergence**: Approximately one year after infection, the female worm approaches the skin surface, secreting toxins that induce a painful **skin blister**.
5.  **Release**: When the infected patient seeks relief by immersing the affected limb in cold water, the skin blister ruptures. The female worm contracts and discharges thousands of motile larvae into the water, which are then ingested by fresh **Cyclops**, completing the life cycle.

### Clinical Features 
The clinical manifestations are primarily localized to the skin and subcutaneous tissues due to the migration and emergence of the adult female worm.
*   **Skin Blisters**: Patients present with painful, burning blisters on the skin, typically on the legs or feet.
*   **Local Inflammation**: Erythema, induration, and intense localized pain at the site of the blister.
*   **Allergic Reactions**: Systemic symptoms such as generalized pruritus, urticaria, asthma-like symptoms, and eosinophilia can occur due to the release of worm antigens.
*   **Secondary Infections**: The ruptured blister leaves a superficial ulcer that is highly susceptible to secondary bacterial infections, leading to [[cellulitis]] or [[abscesses]].

### Laboratory Diagnosis
The diagnosis of dracunculiasis is primarily clinical and direct.
*   **Clinical Observation**: Visual identification of the emerging **adult worm** from the **ruptured blister** or ulcer is the definitive diagnostic method.
*   **Microscopy**: Detection of the characteristic larvae in fluid washed from the ruptured skin blister when it is exposed to cold water.
*   **Radiology**: X-rays can occasionally detect dead, calcified worms embedded within the subcutaneous tissues or muscle.
*   **Blood Tests**: **Blood eosinophilia** is often present, along with elevated IgE levels.

### Treatment and Management
*   **Mechanical Extraction**: The cornerstone of treatment is the physical **worm removal**. This is traditionally done by grasping the emerging worm and slowly, gently rolling it around a small stick (like a matchstick) over several days or weeks to avoid breaking the worm. Breaking the worm can cause a severe inflammatory reaction and secondary bacterial infection.
*   **Pharmacotherapy**: Anthelmintic drugs such as **[[Albendazole]]** or **[[Metronidazole]]** are utilized. These drugs do not necessarily kill the worm but significantly reduce the local inflammation, making the mechanical extraction easier and faster.
*   **Symptomatic Care**: Wound care, sterile dressings, and tetanus prophylaxis are crucial to prevent secondary bacterial SSTIs. 

### Prevention
*   **Water Filtration**: Filtering drinking water through fine-mesh cloth (nylon filters) to remove the Cyclops.
*   **Source Protection**: Preventing infected individuals with emerging worms from wading in or bathing in drinking water sources (step wells, ponds).
*   **Vector Control**: Chemical treatment of water sources using temephos to kill the intermediate host (Cyclops).

*Mnemonic to remember the basics of Dracunculiasis:*
**W-O-R-M**
**W** - **W**ater ingestion (contains **Cyclops**)
**O** - **O**bserve the blister on the skin
**R** - **R**oll out slowly on a stick
**M** - **M**etronidazole / **M**ebendazole/Albendazole used as adjuncts.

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
