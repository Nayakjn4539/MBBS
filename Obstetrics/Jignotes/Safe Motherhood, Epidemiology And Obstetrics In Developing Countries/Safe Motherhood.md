---
status: pending
tags: []
subject: Obstetrics
topic: Safe Motherhood, Epidemiology And Obstetrics In Developing Countries
up: 280
---

# Safe Motherhood

**Definition and Origin**
The `Safe Motherhood Initiative was conceived by the [[World Health Organization#World Health Organization|World Health Organization]] in 1987 at a conference in Nairobi, Kenya. It represents a global effort to reduce maternal deaths significantly, originally targeting a 50% reduction by the year 2000 and subsequently extended. The core objective is to enhance the quality and safety of girls' and women's lives through a combination of health and non-health strategies.

> [!warning] Diagram Alert
> flow chart illustrating the pillars of safe motherhood and their interconnected impact on maternal survival

#### The Pillars of Safe Motherhood

The strategies and interventions outlined by the WHO are referred to as the pillars of safe motherhood. These are integrated approaches to ensure maternal and newborn health.

- **Family Planning Services**: Ensures individuals and couples have the information and services to plan the timing, number, and spacing of pregnancies, thereby preventing `unwanted pregnancies and unsafe abortions.
- **[[Grand multipara#Antenatal Care|Antenatal Care]]**: Early detection and management of complications. Includes risk assessment, tetanus toxoid immunization, and daily `iron-folic acid supplementation for at least 100 days.
- **Clean and Safe Delivery**: Ensures all birth attendants have the necessary knowledge, skills, and equipment. A strict adherence to the "three cleans" must be maintained: clean hands, clean perineal area, and clean umbilical area. Includes routine resuscitation at birth and prevention of [[hypothermia]] and infection.
- **[[Postnatal Care]]**: Support to restore the health of the mother, care for the newborn, and promotion of early and exclusive `breastfeeding.
- **Safe Abortion Services**: Provision of safe medical termination and management of post-abortion complications.
- **Emergency Obstetric Care** (**EmOC**): Provision of life-saving care for complications of pregnancy and labor.

**Mnemonic to remember the Pillars:**
**FACES** of Safe Motherhood
**F**amily planning
**A**ntenatal care
**C**lean and safe delivery
**E**mergency obstetric care
**S**afe abortion & postnatal care

#### Emergency Obstetric Care (EmOC) and Life-Saving Interventions

The time between the onset of an obstetric emergency and the availability of treatment is highly crucial. Comprehensive EmOC must be provided at [[Levels of Health Care\|First Referral Units]] (FRUs) and `Community Health Centers.

- **Facilities at FRUs**: Anesthetic service, `vacuum delivery, `blood transfusion facilities, `cesarean delivery, `manual removal of placenta, safe abortion services, and `contraceptive services including sterilization.
- **Life-Saving Drugs**:
  - [[Misoprostol]] (for prevention of PPH).
  - [[Oxytocin]] (for management of PPH).
  - [[Magnesium sulfate]] (for eclampsia).
  - [[Ampicillin]] and [[Metronidazole]] (for infection control).
- **Life-Saving Interventions**:
  - Digital removal of products of conception (for incomplete abortion with bleeding).
  - [[Active management of third stage of labor]] (AMTSL).
  - Maintaining a [[partograph]] to allow early diagnosis of prolonged and obstructed labor.

#### National Socio-Demographic Goals for 2015

Formulated under the National Population Policy (2000) and the [[National Health Mission\|National Rural Health Mission]] (NRHM) 2005, India set specific goals to monitor the success of the Safe Motherhood initiative.

| Parameters                                             | Target Level (By 2015) |
| :----------------------------------------------------- | :--------------------- |
| `Total fertility rate                                  | < 2.1                  |
| Maternal mortality ratio (per 100,000 live births) | < 100                  |
| `Infant mortality rate                                 | < 30                   |
| Antenatal care coverage (%)                        | 100%                   |
| `Institutional deliveries (%)                          | 80%                    |

#### Key Health Programs and Community Interventions (India)

To overcome the social, financial, and physical barriers women face in utilizing health care, the government implemented major strategies under `Reproductive and Child Health (RCH) program II and the NRHM.

- **National Rural Health Mission (NRHM)**: Initiated in 2005 to provide affordable, quality health care to the poorest households in remote regions, heavily focusing on reducing maternal and infant mortality.
- **Accredited Social Health Activist (ASHA)**:
  - Acts as a female link person between the village beneficiaries and the `Auxiliary Nurse Midwife (ANM) and doctor at the FRU.
  - Usually, one ASHA is selected per 1,000 population.
  - Equipped with a drug kit containing essential allopathic and AYUSH drugs to provide primary medical care for minor ailments.
  - Promotes immunization, creates awareness regarding health and nutrition, and provides referral and escort services to pregnant women.
- **[[Institutional deliveries can reduce maternal mortality to a great extent\|Janani Suraksha Yojana]] (JSY)**: A scheme aimed at improving the rate of institutional deliveries among poor pregnant women by providing cash assistance and incentives, facilitated by the ASHA workers.
- **Integrated Management of Neonatal and Childhood Illness (IMNCI)**: Since care of the newborn is a continuum of safe motherhood, the government introduced IMNCI for skilled care at birth and home-based newborn care.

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
