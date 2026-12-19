---
status: pending
tags: []
subject: Microbiology
topic: Nematodes
up: 309
---

# Enterobius Vermicularis

### General Characteristics and Classification
* **Scientific Name**: Enterobius vermicularis
* **Common Names**: Pinworm, Threadworm
* **Phylum**: Nemathelminths
* **Class**: Secernentea
* **Family**: Oxyuridae

*(Note: Enterobius gregorii was previously considered a distinct species but is now recognized as a younger stage of Enterobius vermicularis)*

### Habitat
The adult worms exclusively infect humans and remain firmly attached to the mucosa of the large intestine, specifically localized in the:
* Cecum
* Appendix
* Adjacent portions of the colon

### Morphology

#### 1. Adult Worm
Adult worms are small, white, and look like short pieces of thread. They possess distinctive structural features at the anterior end, including wing-like expansions called **cervical alae** and a **double-bulb esophagus**.

| Feature | Male Worm | Female Worm |
| :--- | :--- | :--- |
| **Size** | 2–5 mm × 0.1–0.2 mm (Smaller) | 8–13 mm × 0.3–0.5 mm (Larger) |
| **Tail Shape** | Curved ventrally with a single spicule | Straight, long, and pointed (pin-like) |
| **Lifespan** | Dies soon after fertilization | Survives longer, migrates to lay eggs |

#### 2. Egg
The eggs of Enterobius vermicularis have a highly characteristic appearance and are diagnostic for the infection.
* **Shape**: Plano-convex (one side is flat, the other side is convex).
* **Size**: 50–60 µm long × 20–30 µm wide.
* **Color**: Colorless and **non-bile stained**.
* **Content**: Contains a fully developed tadpole-like larva (L1 larva) when passed.
* **Properties**: Light enough to float in a saturated salt solution.

> [!warning] Diagram Alert
> microscopic morphology of enterobius vermicularis egg showing the classic plano-convex shape with a coiled larva inside

### Life Cycle
Enterobius vermicularis has a simple, direct life cycle occurring entirely within a single host.

* **Host**: Humans (No intermediate host is required).
* **Infective Stage**: Embryonated eggs containing the L1 larva.

#### Modes of Transmission
1. **Feco-oral route**: Direct ingestion of contaminated food or water.
2. **Autoinfection**: Scratching the itchy perianal area transfers eggs to the fingers/nails, which are then carried to the mouth.
3. **Aerosol inhalation**: Airborne eggs from contaminated bedsheets or clothing are inhaled and subsequently swallowed.
4. **Retrograde infection**: Eggs hatch on the perianal skin, and the larvae migrate back through the anus into the rectum and colon to develop into adults.

#### Stages of Development
1. **Ingestion**: Embryonated eggs are swallowed.
2. **Hatching**: Eggs hatch in the small intestine, releasing larvae.
3. **Maturation**: Larvae undergo two molts and migrate to the cecum where they mature into adult worms.
4. **Fertilization**: Male and female worms mate in the cecum. The male typically dies, while the gravid female becomes engorged with eggs.
5. **Egg Laying**: The gravid female migrates down the rectum and emerges out of the anus at night to deposit large batches of eggs (10,000–15,000) on the perianal skin and perineal folds.
6. **Infectivity**: The laid eggs mature rapidly and become infective within 6 hours.

*(The entire life cycle takes approximately 2 to 6 weeks to complete).*

> [!warning] Diagram Alert
> life cycle of enterobius vermicularis showing ingestion of eggs, hatching in the gut, migration of gravid females to the perianal region at night, and autoinfection

### Clinical Features (Enterobiasis / Oxyuriasis)
Most infections are asymptomatic, but when the worm burden is high, symptomatic disease occurs.

* **Perianal Pruritus (Pruritus ani)**: The hallmark symptom. Intense itching around the anus, especially at night, caused by the migrating female worms and their irritating secretions.
* **Skin Excoriation**: Persistent scratching can lead to skin breakdown and secondary bacterial infections.
* **Sleep Disturbances**: Agitation, insomnia, and [[Surgery/Jignotes/Urinary System/Enuresis]] (bedwetting) in children due to severe nocturnal itching.
* **Appendicitis**: Adult worms can migrate into the lumen of the appendix, causing inflammation and mimicking acute appendicitis.
* **Ectopic Infections**: In females, worms can migrate aberrantly into the [[vagina]], [[uterus]], or [[fallopian tubes]], leading to vaginitis, [[salpingitis]], or [[pelvic inflammatory disease]] (PID).

**Mnemonic for Clinical Features of Enterobiasis**: **P-A-S-E**
* **P** - Pruritus ani (hallmark)
* **A** - Appendicitis 
* **S** - Sleep disturbances
* **E** - Ectopic infections (e.g., Vaginitis) / Enuresis

### Laboratory Diagnosis
Because the female worm lays eggs on the perianal skin rather than in the bowel lumen, routine stool examination is rarely positive for eggs (only ~5% detection rate).

#### 1. Swab Techniques (Gold Standard)
* **NIH swab (National Institute of Health swab)**: A specialized swab used to collect perianal specimens.
* **Cellophane Tape Method (Scotch Tape Test)**: A piece of clear adhesive tape is pressed firmly against the unwashed perianal skin. 
* *Optimal Timing*: Samples must be collected early in the morning before the patient washes, defecates, or gets out of bed. 
* *Procedure*: The tape is placed on a glass slide and examined under the microscope for characteristic plano-convex, non-bile stained eggs. Multiple consecutive daily swabs (up to 3 to 5 days) may be required to completely rule out infection.

#### 2. Detection of Adult Worms
* Adult worms may occasionally be noticed by parents in the child's perianal region, in pajamas, or floating on the surface of freshly passed stool.

### Treatment
Since transmission within families is highly efficient, **treating the entire household simultaneously** is highly recommended to prevent reinfection.

* **[[Albendazole]]**: 400 mg as a single oral dose.
* **[[Mebendazole]]**: 100 mg as a single oral dose.
* **[[Pyrantel pamoate]]**: 11 mg/kg (up to 1 g) as a single oral dose.

*Crucial Treatment Protocol*: A **repeat dose** of the chosen medication is required **2 weeks later**. The initial dose kills adult worms but does not kill developing eggs; the second dose eliminates any newly hatched worms before they can mature and lay new eggs.

### Prevention
* Meticulous hand hygiene (washing hands after using the toilet and before eating).
* Trimming fingernails short to prevent trapping of eggs.
* Frequent washing of bed linens, pajamas, and underwear in hot water.
* Treating asymptomatic household contacts.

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
