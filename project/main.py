# imports de arquivos de interface
from ui.app_bar.app_bar import AppBar
from ui.player_section.section_player import PlayerSection
from ui.settings.screen_settings import ScreenSettings
from ui.navigation.tabs import TabsNavigation
from ui.others.colors import color
from ui.others.overlay_login import OverlayLogin
from ui.loading.loading_services import LoadingServices

# imports de arquivos back-end
from core.utils.utils import Utils
from core.utils.path import AppPaths
from core.services.account_manager import AccountManager
from core.services.controllers.resize_manager import ResizeManager
from core.song.controller.reproduction_manager import ReproductionManager
from core.meta.models.scanner_model import ScannerModel
from core.meta.cache.global_cache import cache_metadata
from core.meta.cache.cache_artists import CacheArtists
from core.lyrics.cache.cache_lyrics import CacheLyrics
from core.services.controllers.state_app import StateApp
from core.network.connection import Connection

# imports de bibliotecas  gerais
from pathlib import Path
import flet as ft
import asyncio, sys, os


os.environ["PYTHONUTF8"] = "1"

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

if hasattr(sys.stderr, "reconfigure"):
    sys.stderr.reconfigure(encoding="utf-8")


def open_profile(current_id: str) -> dict:
    """
        Função para abrir o perfil.json e retornar os dados do perfil da atualc conta logada.

    Args:
        current_id (str) : ID da conta logada atualmente.

    Returns:
        dict : Dicionário contendo as informações do perfil da conta logada
    """
    return Utils.sync_load_json(AppPaths.ACCOUNT / current_id / "profile.json")
   

async def main(page: ft.Page):

    """  Configurações da page e variáveis globais  """

    page.title = "Pulse Music"

    page.window.min_width = 500
    page.window.min_height = 900
    page.window.maximized = True
    page.padding = 0

    page.bgcolor = color.preto_puro_4
    page.theme_mode = ft.ThemeMode.DARK

    page.fonts = {
        "sansita" : r"fonts\SansitaSwashed.ttf",
        "google_sans_flex" : r"fonts\GoogleSansFlex.ttf"
    }
    page.theme = ft.Theme(
        font_family = "google_sans_flex"
    )

    _initializate_services: bool = False


    """  Declarar funções auxiliares  """

    # configurações do app
    def open_configurations():
        """
            Função para abrir as configurações em overlay.
        """     
        
        page.overlay.append(ScreenSettings(page))
        page.update()


    def set_win_width(value: int = 500):
        page.window.min_width = value
        page.update()

        print(
            f"[MAIN]: novo tamanho mínimo da janela: {page.window.min_width}"
        )


    def set_maximized_window(value: bool = True):
        page.window.maximized = value
        page.update()
        
        print(
            f"[MAIN]: janela maximizada: {page.window.maximized}"
        )


    # carregamento de cache
    async def load_cache():
        data: dict = await Utils.async_load_json(
            AppPaths.ACCOUNT / AccountManager.accounts_cache.get("current_account") / "music" / "songs.json"
        )
        cache_metadata.load(data)
        
        await CacheArtists.load()
        CacheLyrics.load_cache()


    # função para validar o login
    async def validate_login() -> bool:
        """
            Função que valida o login. 
              →  Retorna True se houver alguma conta logada. StateApp.notify(
                          event = "set_min_width",
                          data = 860
                      )
              →  Retorna False de nenhuma conta existir/estiver logada.
        """

        current_id = AccountManager.read_current_account_index()

        if current_id is None: return False
        
        data = AccountManager.search_account_index(current_id)
        profile = open_profile(current_id)

        AccountManager.load_account(
            account_id = current_id,
            base_path = Path(data["base_path"]),   
            data = profile
        )

        return True

        
    # overlay do primeiro login
    async def open_overlay():
        _overlay = OverlayLogin(page)

        page.overlay.append(_overlay)
        page.update()

        await _overlay.login_finished.wait()

        _overlay.opacity = 0
        _overlay.update()

        await asyncio.sleep(1)

        page.overlay.remove(_overlay)
        page.update()


    # alteração de conta
    def when_alter_account():
        tabs.reload()


    # validar conexão
    async def start_connection():
        await Connection.start_loop_connection(page)


    # validando argumento do scanner
    async def start_scanner():
        await ScannerModel.async_start_scanner(page)


    #  iniciando os serviços do player.
    async def open_services_overlay():
        overlay = LoadingServices(page)

        page.overlay.append(overlay)
        page.update()

        await asyncio.sleep(1)

        await overlay.start()
        await overlay.services_finished.wait()

        await asyncio.sleep(0.5)

        overlay.opacity = 0
        overlay.update()

        await asyncio.sleep(1)

        page.overlay.remove(overlay)
        page.update()

    
    """  Validar login  """

    # carrega uma overlay dinâmivo para o usuário fazer o login via google, quando terminar acontece uma animação fade out e carrega o restante de todo o app.
    if not await validate_login():
        """  INICIALIZAÇÃO DE SERVIÇOS AUXILIARES  """
        await open_services_overlay()
        await open_overlay()

        _initializate_services = True


    """  Carregar cache  """

    await load_cache()
    

    """  Criar componentes principais  """

    page.appbar = AppBar(
        open_configurations = open_configurations, 
        page = page
    )
    tabs = TabsNavigation(page)
    player = PlayerSection(page)

    
    """  Carregando componentes  """

    tabs.load()
    player.load()


    """  Adicionando componentes a page  """
    
    page.add(
        ft.SafeArea(
            expand = True,

            content = ft.Stack(
                expand = True,
                
                controls = [
                    ft.Column(
                        expand = True,
                        spacing = 0,

                        controls = [
                            tabs,
                            player.compact
                        ]
                    ),

                    player.expanded
                ]
            )
        )
    )


    """  Registrando callbacks dos componentes  """

    # callbacks individuais dos componentes
    StateApp.register_callback(
        event = 'actualization_components_when_alter_account',
        func = when_alter_account
    )
    StateApp.register_callback(
        event = "set_min_width",
        func = set_win_width
    )
    StateApp.register_callback(
        event = "set_maximized_window",
        func = set_maximized_window
    )

    tabs.connect()
    player.connect()
    

    """  Inicializações gerais  """

    tabs.playlist.load_playlists()
    tabs.search_music.start_animation()
    tabs.load_favorites()
    
    page.on_resized = ResizeManager.to_execute
    

    """  Notificação e execução de eventos globais  """
    
    page.run_task(start_scanner)
    page.run_task(start_connection)


    """  INICIALIZAÇÃO DE SERVIÇOS AUXILIARES  """
    if not _initializate_services:
        await open_services_overlay()


if __name__ == "__main__":
    asyncio.run(
        ft.app_async(
            target = main, 
            assets_dir = "assets"
        )
    )