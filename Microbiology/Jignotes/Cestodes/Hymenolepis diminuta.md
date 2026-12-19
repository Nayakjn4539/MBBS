---
status: pending
tags: []
subject: Microbiology
topic: Cestodes
up: 294
---

# Hymenolepis diminuta

### General Characteristics of Hymenolepis diminuta
*   Hymenolepis diminuta, commonly known as the rat tapeworm, is a cestode that primarily infects rodents.
*   Human infection is extremely rare, with fewer than 500 cases reported globally, mostly from countries like India, Japan, Italy, and the USA.
*   Unlike its close relative [[Hymenolepis nana]], it strictly follows an indirect life cycle and requires an intermediate host to complete its development.

### Morphology
#### Adult Worm
*   **Size:** It is significantly larger than *H. nana*, measuring 20–60 cm in length.
*   **Scolex:** The head bears four suckers and an apical rostellum, but it is unique because the rostellum lacks hooklets.
*   **Proglottids:** The body comprises a large number of segments, typically ranging from 800 to 1,000 proglottids.

#### Egg
*   **Size & Shape:** The eggs are large, measuring 60–80 µm.
*   **Internal Structure:** The egg contains an oncosphere (embryo), but notably, **polar filaments are absent**.
*   **Staining:** Unlike *H. nana*, the eggs of *H. diminuta* are **bile stained** when passed in feces.

> [!warning] Diagram Alert
> Microscopic appearance of a large, bile-stained Hymenolepis diminuta egg lacking polar filaments

### Life Cycle and Transmission
*   **Definitive Host:** Rats and other rodents are the natural hosts; humans act as accidental definitive hosts.
*   **Intermediate Host:** Various insects, including lepidopterans, myriapods, and beetles. Rat fleas can also serve as intermediate hosts.
*   **Infective Stage:** The cysticercoid larva residing within the infected insect.
*   **Mode of Transmission:** Humans (particularly children) acquire the infection accidentally by the ingestion of infected insects (such as beetles or [[fleas]]) that are contaminating food items like cereals or grains.
*   **Development:** After ingestion, the cysticercoid larva is released in the small intestine, where it attaches to the mucosa via its scolex and matures into an adult worm.

### Clinical Features
*   The majority of infections are asymptomatic due to the rarity and typically low worm burden in humans.
*   When symptomatic, it may present with mild gastrointestinal complaints such as [[Chronic abdominal pain|abdominal pain]], indigestion, [[Epidemiology & control of acute diarrheal disease\|diarrhea]], and anorexia.

### Laboratory Diagnosis
*   **Stool Microscopy:** The definitive diagnosis is made by demonstrating the characteristic eggs in the feces.
*   The key diagnostic features of the egg are its large size (60–80 µm), the presence of bile staining, and the **absence of polar filaments**.

### Treatment and Prevention
*   **Treatment:** [[Praziquantel]] is the [[Drugs for Threadworm#Drug of Choice|drug of choice]] for treating this tapeworm infection.
*   **Prevention:** Effective rodent control and preventing insect contamination of food and grains are the mainstays of prevention.

### Comparison: Hymenolepis nana vs. Hymenolepis diminuta

| Feature | Hymenolepis nana | Hymenolepis diminuta |
| :--- | :--- | :--- |
| **Common Name** | Dwarf tapeworm | Rat tapeworm |
| **Size** | 1–4 cm | 20–60 cm |
| **Scolex** | Bears 4 suckers, rostellum with **one row of hooklets** | Bears 4 suckers, rostellum **without hooklets** |
| **Proglottids** | < 200 | 800–1,000 |
| **Egg Size** | Smaller (30–47 µm) | Larger (60–80 µm) |
| **Polar Filaments** | **Present** | **Absent** |
| **Bile Staining** | Non-bile stained | **Bile stained** |
| **Life Cycle** | Direct (does not obligately require an intermediate host) | Indirect (always requires an insect intermediate host) |
| **Human Infection** | Common | Rare |

> **Mnemonic to remember *H. diminuta* features:**
> Think of the word **DIMINUTA** as having **DIMINISHED** weapons and strings:
> - **Diminished weapons:** No hooklets on the scolex.
> - **Diminished strings:** No polar filaments in the egg.
> *(Ironically, despite its name, the adult worm is much larger than H. nana!)*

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
