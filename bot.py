import os
from datetime import timedelta
from threading import Thread
import discord
from discord import ui
from discord.ext import commands
from flask import Flask

# ================= ВЕБ-СЕРВЕР (24/7) =================
app = Flask("")


@app.route("/")
def home():
    return "Admin Bot Kazan RP работает 24/7!"


def run_web():
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)


def keep_alive():
    Thread(target=run_web, daemon=True).start()


# ================= КОНФИГУРАЦИЯ =================
TOKEN = os.getenv("DISCORD_TOKEN")
PREFIX = "!"

# ID ролей и каналов (подставь свои актуальные ID)
ADMIN_ACCESS_ROLE_ID = 1576867516423348264   # Роль, которой разрешён доступ к панели (помимо прав Администратора)
DEFAULT_ADMIN_ROLE_ID = 1576867516423348264  # Роль при быстром назначении "Назначить админом"
LOG_CHANNEL_ID = 0                         # ID канала для логов модерации и выдачи ролей (0 = канал вызова)

# Изумрудные эмодзи
EMOJI_SCALES = "<:kzn_scales:1576859023129706497>"
EMOJI_DOT = "<:kzn_dot:1576858761895743549>"
EMOJI_TECH = "<:kzn_wrench:1576858930368356363>"

EMBED_COLOR = discord.Color.from_rgb(16, 214, 107)

# Группы ролей:
# "divider" — роль-разделитель отдела (выдаётся вместе с ролью при назначении)
# "ping"    — роль для пинга при выдаче/снятии роли
# "roles"   — список ролей внутри группы (можно указывать точное имя или ID)
ROLE_GROUPS = {
    "leadership": {
        "label": "Руководство и высшая адм.",
        "emoji": "👑",
        "divider": "一一一一一・Руководство проекта・一一一一一",
        "ping": "Администрация",
        "roles": [
            "• Руководство проекта",
            "• Главный Администратор",
            "• Заместитель Главного Администратора",
            "• ВРиО Зам Главного Администратора",
        ],
    },
    "tech": {
        "label": "Технический отдел",
        "emoji": "🛠️",
        "divider": "一一一一一・Технический отдел・一一一一一",
        "ping": "Администрация",
        "roles": [
            "• Технический администратор",
            "• Технический куратор",
            "• Техническая поддержка",
        ],
    },
    "support_dev": {
        "label": "Поддержка и разработка",
        "emoji": "💻",
        "divider": "一一一一一・Служба поддержки・一一一一一",
        "ping": "Администрация",
        "roles": [
            "• Руководитель службы поддержки",
            "• Специалист службы поддержки",
            "• Главный разработчик",
            "• Разработчик",
            "• Младший разработчик",
        ],
    },
    "curators": {
        "label": "Кураторы и следящие",
        "emoji": "🕵️‍♂️",
        "divider": "一一一一一・Отдел кураторов・一一一一一",
        "ping": "Администрация",
        "roles": [
            "• Главный Куратор",
            "• Старший Куратор",
            "• Куратор",
            "• Куратор фракций",
            "• Медиа куратор",
            "• [🕵️‍♂️] Главный следящий за Фракциями",
            "• [🕵️‍♂️] Заместитель ГСЭФ",
            "[🕵️‍♂️] Следящий за Фракциями",
        ],
    },
    "admin_mod": {
        "label": "Администрация и модерация",
        "emoji": "⚖️",
        "divider": "一一一一一・Администрация・一一一一一",
        "ping": "Администрация",
        "roles": [
            "• Старший администратор",
            "• Администратор",
            "• Донатный администратор",
            "• Младший администратор",
            "• Главный модератор",
            "• Старший модератор",
            "• Модератор",
            "• Донатный модератор",
            "• Младший модератор",
            "Пиар Менеджер",
        ],
    },
    "extra_media": {
        "label": "Доп. роли, фракции и медиа",
        "emoji": "🎬",
        "divider": "一一一一一・Дополнительный・一一一一一",
        "ping": "Администрация",
        "roles": [
            "{📝} Взяточник Москвы",
            "『📢』 Ивентолог",
            "Контент-Мейкер",
            "『📷』 Пинг: СМИ",
            "『📷』 Доступ к чату СМИ",
            "『⚖️』 Разбор жалоб",
            "『➕』 Дополнительные администраторы",
            "『🛠️』 Права для админ состава",
            "『👑』 VIP Игрок",
            "• Партнер",
            "Лидер СМИ",
            "『📢』 Право на проведение ивентов",
            "『🎦』 Content Creator",
            "『📷』 Начинающий Content Creator",
        ],
    },
    "punish_pings": {
        "label": "Наказания и пинги",
        "emoji": "🛑",
        "divider": "一一一一一・Наказания・一一一一一",
        "ping": "Администрация",
        "roles": [
            "『🏝️』 Отпуск",
            "『🛑』 Черный Список Администрации",
            "『🤐』 Мут",
            "『🥶』 Строгий Выговор",
            "『🥶』 Преды 0/5",
            "『🥶』 Пред 1/5",
            "『🥶』 Пред 2/5",
            "『🥶』 Пред 3/5",
            "『🥶』 Пред 4/5",
            "『🥶』 Пред 5/5",
            "『🧳』 Игрок",
            "『🛠️』 Пинг: Разработка",
            "『📰』 Пинг: Информация",
            "『📢』 Пинг: Голосования",
            "『🔗』 Пинг: Оффтоп",
            "『💼』 Пинг: Наборы",
        ],
    },
}
# =================================================

intents = discord.Intents.default()
intents.message_content = True
intents.members = True


def has_admin_access(member: discord.Member) -> bool:
    return member.guild_permissions.administrator or any(
        role.id == ADMIN_ACCESS_ROLE_ID for role in member.roles
    )


def resolve_role(guild: discord.Guild, ref: str | int | None) -> discord.Role | None:
    if ref is None:
        return None
    if isinstance(ref, int):
        return guild.get_role(ref)
    raw = ref.strip()
    if raw.isdigit():
        role_by_id = guild.get_role(int(raw))
        if role_by_id:
            return role_by_id
    for role in guild.roles:
        if role.name == raw:
            return role
    normalized = raw.replace("一一一一一", "").replace("・", "").strip().lower()
    for role in guild.roles:
        candidate = role.name.replace("一一一一一", "").replace("・", "").strip().lower()
        if normalized and normalized in candidate:
            return role
    return None


def parse_duration(raw: str) -> timedelta | None:
    """Форматы: 10m, 2h, 1d, 30s или '0' для снятия мута."""
    text = raw.strip().lower()
    if text in ("0", "снять", "off", "remove"):
        return timedelta(seconds=0)
    if len(text) < 2:
        return None
    unit, num = text[-1], text[:-1]
    if not num.isdigit():
        return None
    value = int(num)
    if value <= 0:
        return None
    max_days = 28
    if unit == "s":
        return timedelta(seconds=min(value, 86400 * max_days))
    if unit == "m":
        return timedelta(minutes=min(value, 1440 * max_days))
    if unit == "h":
        return timedelta(hours=min(value, 24 * max_days))
    if unit == "d":
        return timedelta(days=min(value, max_days))
    return None


async def send_log(
    guild: discord.Guild,
    fallback_channel: discord.abc.Messageable | None,
    title: str,
    description: str,
    ping_role: discord.Role | None = None,
):
    target = guild.get_channel(LOG_CHANNEL_ID) if LOG_CHANNEL_ID else fallback_channel
    if not isinstance(target, discord.TextChannel):
        return
    embed = discord.Embed(title=title, description=description, color=EMBED_COLOR)
    content = ping_role.mention if ping_role else None
    await target.send(content=content, embed=embed)


def build_panel_embed() -> discord.Embed:
    return discord.Embed(
        title=f"{EMOJI_SCALES} Админ-панель • Kazan RP",
        description=(
            "Централизованное управление участниками, ролями и модерацией сервера.\n\n"
            "**Управление ролями и составом:**\n"
            f"{EMOJI_DOT} {EMOJI_SCALES} **Назначить админом** — быстрая выдача роли администратора.\n"
            f"{EMOJI_DOT} **Изменить роли** — выбор отдела и роли с выдачей разделителя и пингом.\n"
            f"{EMOJI_DOT} **Снять роль** — снятие выбранной роли из отдела.\n\n"
            "**Модерация:**\n"
            f"{EMOJI_DOT} {EMOJI_TECH} **Сменить ник** — изменение серверного никнейма.\n"
            f"{EMOJI_DOT} **Мут / Кик / Бан** — выдача наказаний с указанием причины."
        ),
        color=EMBED_COLOR,
    )


# ================= МОДАЛЬНЫЕ ОКНА =================
class NicknameModal(ui.Modal, title="Смена никнейма"):
    def __init__(self, target: discord.Member):
        super().__init__()
        self.target = target
        self.nickname = ui.TextInput(
            label="Новый никнейм (пусто — сбросить)",
            placeholder="Например: Иван Иванов",
            required=False,
            max_length=32,
        )
        self.add_item(self.nickname)

    async def on_submit(self, interaction: discord.Interaction):
        new_nick = self.nickname.value.strip() or None
        try:
            await self.target.edit(nick=new_nick, reason=f"Смена ника ({interaction.user})")
            await send_log(
                interaction.guild,
                interaction.channel,
                f"{EMOJI_TECH} Смена никнейма",
                f"**Участник:** {self.target.mention}\n**Новый ник:** `{new_nick or 'Сброшен'}`\n**Модератор:** {interaction.user.mention}",
            )
            await interaction.response.send_message(
                f"✅ Никнейм {self.target.mention} обновлён на `{new_nick or 'стандартный'}`.",
                ephemeral=True,
            )
        except discord.Forbidden:
            await interaction.response.send_message("❌ Недостаточно прав для смены никнейма этому участнику.", ephemeral=True)


class MuteModal(ui.Modal, title="Выдача / снятие мута"):
    def __init__(self, target: discord.Member):
        super().__init__()
        self.target = target
        self.duration = ui.TextInput(
            label="Срок (10m, 2h, 1d или 0 для снятия)",
            placeholder="Например: 30m",
            required=True,
            max_length=15,
        )
        self.reason = ui.TextInput(
            label="Причина",
            placeholder="Укажите причину",
            required=False,
            max_length=200,
        )
        self.add_item(self.duration)
        self.add_item(self.reason)

    async def on_submit(self, interaction: discord.Interaction):
        delta = parse_duration(self.duration.value)
        if delta is None:
            await interaction.response.send_message("❌ Укажите срок в формате `10m`, `2h`, `1d` или `0`.", ephemeral=True)
            return
        reason = self.reason.value.strip() or "Не указана"
        try:
            until = None if delta.total_seconds() == 0 else discord.utils.utcnow() + delta
            await self.target.timeout(until, reason=f"Мут ({interaction.user}): {reason}")
            status = "Мут снят" if until is None else f"Выдан мут на `{self.duration.value.strip()}`"
            await send_log(
                interaction.guild,
                interaction.channel,
                "🔇 Модерация • Мут",
                f"**Участник:** {self.target.mention}\n**Действие:** {status}\n**Причина:** `{reason}`\n**Модератор:** {interaction.user.mention}",
            )
            await interaction.response.send_message(f"✅ {status} для {self.target.mention}.", ephemeral=True)
        except discord.Forbidden:
            await interaction.response.send_message("❌ Недостаточно прав для выдачи мута этому участнику.", ephemeral=True)


class KickModal(ui.Modal, title="Кик участника"):
    def __init__(self, target: discord.Member):
        super().__init__()
        self.target = target
        self.reason = ui.TextInput(
            label="Причина кика",
            placeholder="Укажите причину",
            required=False,
            max_length=200,
        )
        self.add_item(self.reason)

    async def on_submit(self, interaction: discord.Interaction):
        reason = self.reason.value.strip() or "Не указана"
        try:
            await self.target.kick(reason=f"Кик ({interaction.user}): {reason}")
            await send_log(
                interaction.guild,
                interaction.channel,
                "👢 Модерация • Кик",
                f"**Участник:** {self.target} (`{self.target.id}`)\n**Причина:** `{reason}`\n**Модератор:** {interaction.user.mention}",
            )
            await interaction.response.send_message(f"✅ {self.target.mention} кикнут.", ephemeral=True)
        except discord.Forbidden:
            await interaction.response.send_message("❌ Недостаточно прав для кика этого участника.", ephemeral=True)


class BanModal(ui.Modal, title="Бан участника"):
    def __init__(self, target: discord.Member):
        super().__init__()
        self.target = target
        self.days = ui.TextInput(
            label="Удалить сообщения за дней (0–7)",
            placeholder="0",
            required=False,
            max_length=1,
        )
        self.reason = ui.TextInput(
            label="Причина бана",
            placeholder="Укажите причину",
            required=False,
            max_length=200,
        )
        self.add_item(self.days)
        self.add_item(self.reason)

    async def on_submit(self, interaction: discord.Interaction):
        days_raw = (self.days.value or "0").strip()
        if not days_raw.isdigit() or not (0 <= int(days_raw) <= 7):
            await interaction.response.send_message("❌ Укажите число от 0 до 7.", ephemeral=True)
            return
        reason = self.reason.value.strip() or "Не указана"
        try:
            await interaction.guild.ban(
                self.target,
                delete_message_days=int(days_raw),
                reason=f"Бан ({interaction.user}): {reason}",
            )
            await send_log(
                interaction.guild,
                interaction.channel,
                "🔨 Модерация • Бан",
                f"**Участник:** {self.target} (`{self.target.id}`)\n**Причина:** `{reason}`\n**Модератор:** {interaction.user.mention}",
            )
            await interaction.response.send_message(f"✅ {self.target.mention} забанен.", ephemeral=True)
        except discord.Forbidden:
            await interaction.response.send_message("❌ Недостаточно прав для бана этого участника.", ephemeral=True)


# ================= ВЫБОР РОЛЕЙ ПО ГРУППАМ =================
class GroupRolePickView(ui.View):
    def __init__(self, target: discord.Member, group_key: str, mode: str):
        super().__init__(timeout=180)
        self.target = target
        self.group_key = group_key
        self.mode = mode  # "give" или "remove"

        group = ROLE_GROUPS[group_key]
        options = [
            discord.SelectOption(
                label=str(role_ref)[:100],
                value=f"{group_key}:{idx}",
                emoji=group["emoji"],
            )
            for idx, role_ref in enumerate(group["roles"][:25])
        ]

        self.role_menu = ui.Select(
            placeholder=f"Выберите роль ({group['label']})",
            min_values=1,
            max_values=1,
            options=options,
        )
        self.role_menu.callback = self.apply_role
        self.add_item(self.role_menu)

    async def apply_role(self, interaction: discord.Interaction):
        guild = interaction.guild
        group = ROLE_GROUPS[self.group_key]
        idx = int(self.role_menu.values[0].split(":")[1])
        role_ref = group["roles"][idx]

        chosen_role = resolve_role(guild, role_ref)
        divider_role = resolve_role(guild, group.get("divider"))
        ping_role = resolve_role(guild, group.get("ping"))

        if not chosen_role:
            await interaction.response.send_message(
                f"❌ Роль `{role_ref}` не найдена на сервере. Сверьте название или ID в `ROLE_GROUPS`.",
                ephemeral=True,
            )
            return

        try:
            if self.mode == "give":
                to_add = [r for r in (divider_role, chosen_role) if r is not None]
                await self.target.add_roles(*to_add, reason=f"Выдача роли ({interaction.user})")
                verb = "выдана"
            else:
                await self.target.remove_roles(chosen_role, reason=f"Снятие роли ({interaction.user})")
                verb = "снята"

            divider_line = (
                f"\n**Разделитель отдела:** {divider_role.mention}"
                if (divider_role and self.mode == "give")
                else ""
            )
            await send_log(
                guild,
                interaction.channel,
                f"{EMOJI_SCALES} Изменение ролей",
                (
                    f"**Участник:** {self.target.mention}\n"
                    f"**Роль:** {chosen_role.mention} ({verb}){divider_line}\n"
                    f"**Группа:** {group['label']}\n"
                    f"**Выдал / снял:** {interaction.user.mention}"
                ),
                ping_role=ping_role,
            )
            await interaction.response.send_message(
                f"✅ Роль {chosen_role.mention} {verb} для {self.target.mention}.",
                ephemeral=True,
            )
        except discord.Forbidden:
            await interaction.response.send_message(
                "❌ Недостаточно прав: поднимите роль бота выше целевых ролей и участника.",
                ephemeral=True,
            )


class RoleGroupStepView(ui.View):
    def __init__(self, mode: str):
        super().__init__(timeout=180)
        self.mode = mode
        self.target: discord.Member | None = None

        options = [
            discord.SelectOption(label=data["label"][:100], value=key, emoji=data["emoji"])
            for key, data in ROLE_GROUPS.items()
        ]
        self.group_menu = ui.Select(
            placeholder="2. Выберите группу ролей",
            min_values=1,
            max_values=1,
            options=options,
            row=1,
        )
        self.group_menu.callback = self.open_group_roles
        self.add_item(self.group_menu)

    @ui.select(cls=ui.UserSelect, placeholder="1. Выберите участника", min_values=1, max_values=1, row=0)
    async def pick_user(self, interaction: discord.Interaction, select: ui.UserSelect):
        item = select.values[0]
        self.target = item if isinstance(item, discord.Member) else interaction.guild.get_member(item.id)
        await interaction.response.defer()

    async def open_group_roles(self, interaction: discord.Interaction):
        if not self.target:
            await interaction.response.send_message("❌ Сначала выберите участника в первом списке.", ephemeral=True)
            return
        group_key = self.group_menu.values[0]
        await interaction.response.send_message(
            f"**Игрок:** {self.target.mention} | **Группа:** {ROLE_GROUPS[group_key]['label']}",
            view=GroupRolePickView(self.target, group_key, self.mode),
            ephemeral=True,
        )


# ================= ВСПОМОГАТЕЛЬНЫЕ ВЫБОРЫ =================
class QuickAdminSelectView(ui.View):
    def __init__(self):
        super().__init__(timeout=120)

    @ui.select(cls=ui.UserSelect, placeholder="Выберите игрока для назначения админом", min_values=1, max_values=1)
    async def assign_admin(self, interaction: discord.Interaction, select: ui.UserSelect):
        item = select.values[0]
        member = item if isinstance(item, discord.Member) else interaction.guild.get_member(item.id)
        admin_role = interaction.guild.get_role(DEFAULT_ADMIN_ROLE_ID)
        if not member or not admin_role:
            await interaction.response.send_message("❌ Участник или роль администратора не найдены.", ephemeral=True)
            return
        try:
            await member.add_roles(admin_role, reason=f"Назначен админом ({interaction.user})")
            await send_log(
                interaction.guild,
                interaction.channel,
                f"{EMOJI_SCALES} Назначение администратора",
                f"**Новый администратор:** {member.mention}\n**Роль:** {admin_role.mention}\n**Назначил:** {interaction.user.mention}",
                ping_role=admin_role,
            )
            await interaction.response.send_message(f"✅ {member.mention} назначен на роль {admin_role.mention}.", ephemeral=True)
        except discord.Forbidden:
            await interaction.response.send_message("❌ Недостаточно прав для выдачи роли администратора.", ephemeral=True)


class TargetModalTriggerView(ui.View):
    def __init__(self, action: str):
        super().__init__(timeout=120)
        self.action = action  # "nick", "mute", "kick", "ban"

    @ui.select(cls=ui.UserSelect, placeholder="Выберите участника", min_values=1, max_values=1)
    async def pick_member(self, interaction: discord.Interaction, select: ui.UserSelect):
        item = select.values[0]
        member = item if isinstance(item, discord.Member) else interaction.guild.get_member(item.id)
        if not member:
            await interaction.response.send_message("❌ Участник не найден на сервере.", ephemeral=True)
            return

        modals = {
            "nick": NicknameModal,
            "mute": MuteModal,
            "kick": KickModal,
            "ban": BanModal,
        }
        await interaction.response.send_modal(modals[self.action](member))


# ================= ГЛАВНАЯ ПАНЕЛЬ =================
class AdminPanelView(ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    async def _guard(self, interaction: discord.Interaction) -> bool:
        if not isinstance(interaction.user, discord.Member) or not has_admin_access(interaction.user):
            await interaction.response.send_message("❌ У вас нет прав для использования админ-панели.", ephemeral=True)
            return False
        return True

    @ui.button(label="Назначить админом", style=discord.ButtonStyle.success, emoji=EMOJI_SCALES, custom_id="ap_set_admin", row=0)
    async def btn_set_admin(self, interaction: discord.Interaction, button: ui.Button):
        if await self._guard(interaction):
            await interaction.response.send_message("Выберите игрока:", view=QuickAdminSelectView(), ephemeral=True)

    @ui.button(label="Изменить роли", style=discord.ButtonStyle.primary, emoji=EMOJI_DOT, custom_id="ap_change_roles", row=0)
    async def btn_change_roles(self, interaction: discord.Interaction, button: ui.Button):
        if await self._guard(interaction):
            await interaction.response.send_message("Выберите игрока и группу ролей:", view=RoleGroupStepView("give"), ephemeral=True)

    @ui.button(label="Снять роль", style=discord.ButtonStyle.secondary, emoji=EMOJI_DOT, custom_id="ap_remove_role", row=0)
    async def btn_remove_role(self, interaction: discord.Interaction, button: ui.Button):
        if await self._guard(interaction):
            await interaction.response.send_message("Выберите игрока и группу ролей:", view=RoleGroupStepView("remove"), ephemeral=True)

    @ui.button(label="Сменить ник", style=discord.ButtonStyle.secondary, emoji=EMOJI_TECH, custom_id="ap_nick", row=0)
    async def btn_nick(self, interaction: discord.Interaction, button: ui.Button):
        if await self._guard(interaction):
            await interaction.response.send_message("Выберите участника:", view=TargetModalTriggerView("nick"), ephemeral=True)

    @ui.button(label="Мут", style=discord.ButtonStyle.secondary, emoji="🔇", custom_id="ap_mute", row=1)
    async def btn_mute(self, interaction: discord.Interaction, button: ui.Button):
        if await self._guard(interaction):
            await interaction.response.send_message("Выберите участника:", view=TargetModalTriggerView("mute"), ephemeral=True)

    @ui.button(label="Кик", style=discord.ButtonStyle.danger, emoji="👢", custom_id="ap_kick", row=1)
    async def btn_kick(self, interaction: discord.Interaction, button: ui.Button):
        if await self._guard(interaction):
            await interaction.response.send_message("Выберите участника:", view=TargetModalTriggerView("kick"), ephemeral=True)

    @ui.button(label="Бан", style=discord.ButtonStyle.danger, emoji="🔨", custom_id="ap_ban", row=1)
    async def btn_ban(self, interaction: discord.Interaction, button: ui.Button):
        if await self._guard(interaction):
            await interaction.response.send_message("Выберите участника:", view=TargetModalTriggerView("ban"), ephemeral=True)


class AdminBot(commands.Bot):
    async def setup_hook(self):
        self.add_view(AdminPanelView())


bot = AdminBot(command_prefix=PREFIX, intents=intents)


@bot.event
async def on_ready():
    print(f"Бот {bot.user} запущен и готов к работе.")


@bot.command(name="panel")
async def panel_cmd(ctx: commands.Context):
    if not isinstance(ctx.author, discord.Member) or not has_admin_access(ctx.author):
        return
    try:
        await ctx.message.delete()
    except discord.Forbidden:
        pass
    await ctx.send(embed=build_panel_embed(), view=AdminPanelView())


if __name__ == "__main__":
    if not TOKEN:
        raise RuntimeError("Задайте переменную окружения DISCORD_TOKEN перед запуском бота.")
    keep_alive()
    bot.run(TOKEN)
